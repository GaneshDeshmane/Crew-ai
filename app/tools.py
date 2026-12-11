"""Tools the agents can call. Tools in NEEDS_APPROVAL wait for a human click."""
import asyncio
import os
import sys
import tempfile
from urllib.parse import quote_plus

import httpx


async def search_jobs(query: str = "", **_) -> str:
    """Remote jobs from Remotive's public API, plus search links for India-focused boards."""
    q = quote_plus(query)
    links = (f"More: https://www.linkedin.com/jobs/search/?keywords={q}&location=India\n"
             f"      https://internshala.com/jobs/keywords-{q}/\n"
             f"      https://wellfound.com/jobs")
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.get("https://remotive.com/api/remote-jobs", params={"search": query, "limit": 8})
        r.raise_for_status()
        jobs = r.json().get("jobs", [])[:8]
    except (httpx.HTTPError, ValueError) as e:
        return f"Live job search failed ({e}).\n{links}"
    rows = [f"- {j['title']} @ {j['company_name']} ({j.get('candidate_required_location', '?')}) {j['url']}"
            for j in jobs]
    return "\n".join(rows or ["No remote listings matched."]) + "\n" + links


async def travel_links(origin: str = "", destination: str = "", date: str = "", **_) -> str:
    trip = quote_plus(f"flights from {origin} to {destination} on {date}")
    return (f"Trip: {origin} -> {destination} on {date}\n"
            f"Flights: https://www.google.com/travel/flights?q={trip}\n"
            "Trains: https://www.irctc.co.in/nget/train-search\n"
            "Buses: https://www.redbus.in/\n"
            "Live fares and seats are NOT checked; confirm them on the site.")


async def prepare_booking(details: str = "", **_) -> str:
    return f"User approved this itinerary: {details}\nNothing was booked or paid. The user completes payment on the booking site."


async def run_python(code: str = "", **_) -> str:
    """Runs on YOUR machine with a timeout. Not a sandbox: read the code before approving."""
    env = {k: v for k, v in os.environ.items() if k in ("PATH", "SYSTEMROOT", "LANG")}
    with tempfile.TemporaryDirectory() as tmp:
        proc = await asyncio.create_subprocess_exec(
            sys.executable, "-I", "-c", code, cwd=tmp, env=env,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT)
        try:
            out, _unused = await asyncio.wait_for(proc.communicate(), timeout=15)
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()
            return "Timed out after 15s"
    return f"exit {proc.returncode}\n{out.decode(errors='replace')[-4000:]}"


TOOLS = {
    "search_jobs": (search_jobs, 'search_jobs {"query": str}'),
    "travel_links": (travel_links, 'travel_links {"origin": str, "destination": str, "date": str}'),
    "prepare_booking": (prepare_booking, 'prepare_booking {"details": str}'),
    "run_python": (run_python, 'run_python {"code": str}'),
}
NEEDS_APPROVAL = {"run_python", "prepare_booking"}
ROLE_TOOLS = {
    "researcher": ["search_jobs", "travel_links", "prepare_booking"],
    "coder": ["run_python"],
}
