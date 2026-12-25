import os
import secrets

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

templates = Jinja2Templates(directory=Path(__file__).resolve().parents[1] / "templates")
router = APIRouter()


def gate(request: Request):
    if os.getenv("APP_PASSWORD") and not request.session.get("authenticated"):
        raise HTTPException(303, headers={"Location": "/login", "HX-Redirect": "/login"})


@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html")


@router.post("/login")
def login(request: Request, password: str = Form(...)):
    if not secrets.compare_digest(password.encode(), os.getenv("APP_PASSWORD", "").encode()):
        return templates.TemplateResponse(request, "login.html", {"error": "Incorrect password"}, status_code=401)
    request.session["authenticated"] = True
    return RedirectResponse("/", 303)


@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/login", 303)
