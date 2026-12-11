# Crew: a multi-model agent team (FastAPI)

Planner splits a goal, Researcher and Coder do the work, Reviewer sends it back (up to 2 times) until it passes.
Each role can use a different model.

## Run
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # Windows: copy .env.example .env  (then add your key)
    python run.py                    # open http://127.0.0.1:8000

Tests (no API key needed): `python -m pytest`

## Features
| Idea from Grok Bot / Dots | Here |
|---|---|
| Named agents with a job | job-hunter, travel-desk, dev-buddy; add more with POST /bots |
| Remembers past work | last 5 outcomes per bot (SQLite) |
| Teach a task | "Save as skill" reuses a finished run's plan |
| Scheduled routines | "Repeat daily" (only while the server runs) |
| Asks before acting | running code and confirming an itinerary need your click |
| Live team thread | streamed over SSE |

Add a bot:

    curl -X POST http://127.0.0.1:8000/bots -H "X-Crew: 1" -H "Content-Type: application/json" -d '{"name":"mentor","instructions":"Run mock interviews."}'

List or remove routines: `GET /routines`, `DELETE /routines/{id}` (with the X-Crew header).

## Limits
- No booking or payment. Travel gives search links only; fares are not checked.
- No job applications are submitted.
- Approved code runs on your machine with a timeout, not in a sandbox. Read it first.
- No cloud computer or browser control.
- Single user, localhost only. Add real login before deploying.
- Researcher has no general web search yet. With OpenRouter, a model id ending in `:online` adds it (costs extra).

## Where to extend
Add a tool in `app/tools.py` (function, TOOLS entry, ROLE_TOOLS). Put anything with side effects in NEEDS_APPROVAL.
