"""SQLite storage: bots, memory, runs, events, routines, skills."""
import json
import sqlite3
import threading
import time

SCHEMA = """
CREATE TABLE IF NOT EXISTS bots(name TEXT PRIMARY KEY, instructions TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS memory(id INTEGER PRIMARY KEY, bot TEXT, note TEXT, created REAL);
CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, bot TEXT, goal TEXT, status TEXT,
    result TEXT, plan TEXT, pending TEXT, created REAL);
CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, run_id INTEGER, agent TEXT, text TEXT, created REAL);
CREATE TABLE IF NOT EXISTS routines(id INTEGER PRIMARY KEY, bot TEXT, goal TEXT, every_minutes INTEGER, next_run REAL);
CREATE TABLE IF NOT EXISTS skills(name TEXT PRIMARY KEY, goal TEXT, plan TEXT);
"""

DEFAULT_BOTS = {
    "job-hunter": "Find jobs and internships that match the user. Give the apply link for each. Draft tailored pitches when asked. Never claim to have applied.",
    "travel-desk": "Plan trips and compare flight, train and bus options. Give booking links. Never invent fares or seat availability.",
    "dev-buddy": "Write and debug code. Keep solutions small and tested.",
}


class DB:
    def __init__(self, path: str):
        self.lock = threading.Lock()  # sync routes run in a thread pool
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)
        for name, text in DEFAULT_BOTS.items():
            self.run("INSERT OR IGNORE INTO bots VALUES(?,?)", name, text)
        # Runs live in memory while active, so a restart ends them.
        self.run("UPDATE runs SET status='failed', result='Server restarted', pending=NULL "
                 "WHERE status IN ('running','awaiting_approval')")

    def run(self, sql: str, *args) -> int:
        with self.lock:
            cur = self.conn.execute(sql, args)
            self.conn.commit()
            return cur.lastrowid

    def all(self, sql: str, *args) -> list[dict]:
        with self.lock:
            return [dict(r) for r in self.conn.execute(sql, args).fetchall()]

    def one(self, sql: str, *args) -> dict | None:
        rows = self.all(sql, *args)
        return rows[0] if rows else None

    def event(self, run_id: int, agent: str, text: str) -> None:
        self.run("INSERT INTO events(run_id,agent,text,created) VALUES(?,?,?,?)",
                 run_id, agent, text, time.time())

    def set_run(self, run_id: int, **fields) -> None:
        cols = ",".join(f"{k}=?" for k in fields)  # keys are ours, never user input
        values = [json.dumps(v) if isinstance(v, (dict, list)) else v for v in fields.values()]
        self.run(f"UPDATE runs SET {cols} WHERE id=?", *values, run_id)
