import asyncio
import json
import os
import time
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from pydantic import BaseModel, Field

from .crew import Crew
from .db import DB
from .llm import LLM


def create_app(db_path: str = "crew.db", llm: LLM | None = None) -> FastAPI:
    db = DB(db_path)
    crew = Crew(db, llm or LLM())

    @asynccontextmanager
    async def lifespan(_app):
        task = asyncio.create_task(crew.scheduler())
        yield
        task.cancel()

    app = FastAPI(title="Crew", lifespan=lifespan)
    app.state.crew = crew
    # Single-user local app: block DNS rebinding and cross-site POSTs.
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "testserver"])

    @app.middleware("http")
    async def require_header(request: Request, call_next):
        if request.method not in ("GET", "HEAD") and request.headers.get("x-crew") != "1":
            return JSONResponse({"detail": "Missing X-Crew: 1 header"}, status_code=403)
        return await call_next(request)

    class Bot(BaseModel):
        name: str = Field(pattern=r"^[a-z0-9-]{2,30}$")
        instructions: str = Field(min_length=5, max_length=2000)

    class RunIn(BaseModel):
        bot: str
        goal: str = Field(min_length=3, max_length=4000)
        image_url: str | None = None
        skill: str | None = None

    class Decision(BaseModel):
        approved: bool

    class Routine(BaseModel):
        bot: str
        goal: str = Field(min_length=3, max_length=4000)
        every_minutes: int = Field(ge=15)

    class Skill(BaseModel):
        name: str = Field(pattern=r"^[a-z0-9-]{2,30}$")

    def need(row, what):
        if not row:
            raise HTTPException(404, f"{what} not found")
        return row

    def need_bot(name):
        need(db.one("SELECT 1 FROM bots WHERE name=?", name), "Bot")

    def get_run_row(run_id):
        row = need(db.one("SELECT * FROM runs WHERE id=?", run_id), "Run")
        row["plan"] = json.loads(row["plan"]) if row["plan"] else None
        row["pending"] = json.loads(row["pending"]) if row["pending"] else None
        return row

    @app.get("/")
    def index():
        return FileResponse(Path(__file__).parent / "static" / "index.html")

    @app.get("/bots")
    def bots():
        return db.all("SELECT * FROM bots")

    @app.post("/bots")
    def save_bot(bot: Bot):
        db.run("INSERT OR REPLACE INTO bots VALUES(?,?)", bot.name, bot.instructions)
        return bot

    @app.post("/runs")
    async def start_run(body: RunIn):
        need_bot(body.bot)
        if body.skill:
            need(db.one("SELECT 1 FROM skills WHERE name=?", body.skill), "Skill")
        return {"id": crew.start(body.bot, body.goal, body.image_url, body.skill)}

    @app.get("/runs/{run_id}")
    def get_run(run_id: int):
        return get_run_row(run_id) | {"events": db.all("SELECT * FROM events WHERE run_id=? ORDER BY id", run_id)}

    @app.get("/runs/{run_id}/stream")
    async def stream(run_id: int):
        get_run_row(run_id)

        async def events():
            last, state = 0, None
            while True:
                for e in db.all("SELECT * FROM events WHERE run_id=? AND id>? ORDER BY id", run_id, last):
                    last = e["id"]
                    yield f"event: message\ndata: {json.dumps(e)}\n\n"
                run = get_run_row(run_id)
                now = (run["status"], json.dumps(run["pending"]))
                if now != state:
                    state = now
                    yield f"event: state\ndata: {json.dumps(run)}\n\n"
                if run["status"] in ("done", "failed"):
                    return
                await asyncio.sleep(0.5)

        return StreamingResponse(events(), media_type="text/event-stream")

    @app.post("/runs/{run_id}/decision")
    async def decision(run_id: int, body: Decision):
        if not crew.decide(run_id, body.approved):
            raise HTTPException(409, "Nothing is waiting for approval")
        return {"ok": True}

    @app.post("/runs/{run_id}/skill")
    def teach(run_id: int, body: Skill):
        run = get_run_row(run_id)
        if run["status"] != "done":
            raise HTTPException(409, "Only finished runs can be saved")
        db.run("INSERT OR REPLACE INTO skills VALUES(?,?,?)", body.name, run["goal"], json.dumps(run["plan"]))
        return {"ok": True}

    @app.get("/skills")
    def skills():
        return db.all("SELECT name, goal FROM skills")

    @app.get("/routines")
    def routines():
        return db.all("SELECT * FROM routines")

    @app.post("/routines")
    def add_routine(body: Routine):
        need_bot(body.bot)
        rid = db.run("INSERT INTO routines(bot,goal,every_minutes,next_run) VALUES(?,?,?,?)",
                     body.bot, body.goal, body.every_minutes, time.time() + body.every_minutes * 60)
        return {"id": rid}

    @app.delete("/routines/{routine_id}")
    def delete_routine(routine_id: int):
        db.run("DELETE FROM routines WHERE id=?", routine_id)
        return {"ok": True}

    return app


def load_env(path: str = ".env") -> None:
    if Path(path).exists():
        for line in Path(path).read_text().splitlines():
            key, sep, value = line.partition("=")
            if sep and value.strip() and not key.lstrip().startswith("#"):
                os.environ.setdefault(key.strip(), value.strip())
