import json
import os
import secrets
from datetime import date, datetime
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, StringConstraints
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from sqlalchemy.orm import Session

from app.models import IngestRun, Job, database

router = APIRouter()
Name = Annotated[str, StringConstraints(min_length=1, max_length=300)]
CATEGORIES = ("Internship", "Fellowship", "Full-Time", "Part-Time", "Contract", "Research", "Other")


class JobInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    position: Name
    company: Name
    job_url: HttpUrl | None = None
    industry: str | None = None
    role_type_raw: str | None = None
    location: str | None = None
    work_model: Literal["Onsite", "Hybrid", "Remote", "Unknown"] = "Unknown"
    apply_by_raw: str | None = None
    apply_by_date: date | None = None
    salary_range: str | None = None
    summary: str = Field(default="", max_length=700)
    qualification_match: str | None = None
    career_relevance: int | None = Field(default=None, ge=1, le=5)


class Batch(BaseModel):
    source: Name
    jobs: list[JobInput] = Field(max_length=1000)


def normalize_role(raw):
    text = (raw or "").casefold().replace("-", " ")
    for term, category in zip(("intern", "fellow", "full time", "part time", "contract", "research"), CATEGORIES):
        if term in text:
            return category
    return "Other"


def deadline(raw):
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%B %d, %Y", "%b %d, %Y"):
        try:
            return datetime.strptime(raw or "", fmt).date()
        except ValueError:
            continue
    return None


def import_batch(db, batch):
    inserted = 0
    insert = sqlite_insert if db.get_bind().dialect.name == "sqlite" else pg_insert
    for job in batch.jobs:
        values = job.model_dump()
        url = str(job.job_url) if job.job_url else None
        key = json.dumps([" ".join(s.casefold().split()) for s in (job.position, job.company)])
        match = Job.fallback_key == key if url else Job.identity_key == key
        if db.scalar(select(Job.id).where(match).limit(1)) is not None:
            continue
        values.update(identity_key=key, job_url=url, fallback_key=None if url else key, source=batch.source,
                      role_category=normalize_role(job.role_type_raw),
                      apply_by_date=job.apply_by_date or deadline(job.apply_by_raw))
        statement = insert(Job).values(**values).on_conflict_do_nothing().returning(Job.id)
        inserted += db.scalar(statement) is not None
    received = len(batch.jobs)
    db.add(IngestRun(source=batch.source, total_received=received, added_count=inserted, skipped_count=received-inserted))
    db.commit()
    return {"received": received, "added": inserted, "skipped": received-inserted}


@router.post("/api/ingest/batch")
def ingest(batch: Batch, x_ingest_api_key: str = Header(default=""), db: Session = Depends(database)):
    key = os.getenv("INGEST_API_KEY", "")
    if not key or not secrets.compare_digest(x_ingest_api_key.encode(), key.encode()):
        raise HTTPException(401, "Invalid ingest key")
    return import_batch(db, batch)
