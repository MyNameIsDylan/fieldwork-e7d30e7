import os
import secrets
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.models import Base, engine
from app.routes import auth, ingest, jobs


@asynccontextmanager
async def lifespan(app):
    Base.metadata.create_all(engine)
    yield


secret = os.getenv("SESSION_SECRET")
if os.getenv("APP_PASSWORD") and not secret:
    raise RuntimeError("Set SESSION_SECRET when enabling APP_PASSWORD")

app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(SessionMiddleware, secret_key=secret or secrets.token_hex(32), same_site="lax",
                   https_only=os.getenv("COOKIE_SECURE") == "1")
app.mount("/static", StaticFiles(directory=Path(__file__).with_name("static")), name="static")
for route in (auth.router, ingest.router, jobs.router):
    app.include_router(route)
