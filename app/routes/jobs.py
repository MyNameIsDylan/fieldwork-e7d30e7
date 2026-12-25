import os
from datetime import datetime, timezone
from typing import Literal

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import ValidationError
from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session

from app.models import IngestRun, Job, database
from app.routes.auth import gate, templates
from app.routes.ingest import Batch, CATEGORIES, JobInput, import_batch

router = APIRouter(dependencies=[Depends(gate)])


def board(request, db):
    params = request.query_params
    view = params.get("view", "active")
    query = select(Job).where(Job.is_archived == (view == "archived"))
    if view == "saved" or view == "applied":
        query = query.where(Job.is_saved if view == "saved" else Job.has_applied)
    if params.get("hide_saved"):
        query = query.where(~Job.is_saved)
    if params.get("role"):
        query = query.where(Job.role_category == params["role"])
    keyword = params.get("q", "").strip()
    if keyword:
        fields = (Job.position, Job.company, Job.industry, Job.location, Job.summary)
        query = query.where(or_(*(col.icontains(keyword, autoescape=True) for col in fields)))
    if params.get("sort") == "deadline":
        query = query.order_by(Job.apply_by_date.asc().nulls_last())
    jobs = db.scalars(query.order_by(Job.created_at.desc(), Job.id.desc())).all()
    active = select(func.count()).select_from(Job).where(~Job.is_archived)
    counts = [db.scalar(stmt) for stmt in (active, active.where(Job.is_saved), active.where(Job.has_applied))]
    latest = db.scalar(select(IngestRun).order_by(IngestRun.ran_at.desc(), IngestRun.id.desc()).limit(1))
    partial = request.headers.get("HX-Request") == "true"
    return templates.TemplateResponse(request, "partials/results.html" if partial else "dashboard.html",
        dict(jobs=jobs, counts=counts, latest=latest, categories=CATEGORIES, view=view, params=params,
             today=datetime.now(timezone.utc).date(), locked=bool(os.getenv("APP_PASSWORD")), partial=partial))


@router.get("/")
def dashboard(request: Request, db: Session = Depends(database)):
    return board(request, db)


@router.post("/jobs/{job_id}/track")
def track(job_id: int, request: Request, action: Literal["is_saved","has_applied","application_stage","is_archived"] = Form(),
          value: str = Form(), db: Session = Depends(database)):
    stmt = update(Job).where(Job.id == job_id)
    if action == "application_stage":
        if value not in ("none", "interviewing", "rejected"):
            raise HTTPException(400, "Unknown stage")
        stmt = stmt.where(Job.has_applied).values(application_stage=None if value == "none" else value)
    else:
        if value not in ("true", "false"):
            raise HTTPException(400, "Expected true or false")
        changes = {action: value == "true"}
        if action == "has_applied" and value == "false":
            changes["application_stage"] = None
        stmt = stmt.values(**changes)
    if db.execute(stmt).rowcount == 0:
        if db.get(Job, job_id) is None:
            raise HTTPException(404, "Job not found")
        raise HTTPException(400, "Mark this job as applied first")
    db.commit()
    return board(request, db)


@router.post("/jobs/manual")
def manual(request: Request, position: str = Form(), company: str = Form(), job_url: str = Form(""), summary: str = Form(""),
           role_type_raw: str = Form(""), location: str = Form(""), db: Session = Depends(database)):
    try:
        job = JobInput(position=position, company=company, job_url=job_url or None, summary=summary,
                       role_type_raw=role_type_raw, location=location)
    except ValidationError:
        raise HTTPException(422, "Enter a position, company and a valid HTTP(S) listing URL if supplied.")
    result = import_batch(db, Batch(source="Manual", jobs=[job]))
    if request.headers.get("HX-Request") == "true":
        return board(request, db)
    return RedirectResponse("/?notice=" + ("added" if result["added"] else "duplicate"), 303)
