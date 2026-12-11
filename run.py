import uvicorn

from app.main import create_app, load_env

load_env()
uvicorn.run(create_app(), host="127.0.0.1", port=8000)
