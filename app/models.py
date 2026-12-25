import os
from datetime import date, datetime, timezone

from dotenv import load_dotenv
from sqlalchemy import CheckConstraint, DateTime, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

load_dotenv()
url = os.getenv("DATABASE_URL") or "sqlite:///./dev.db"
for prefix in ("postgres://", "postgresql://"):
    if url.startswith(prefix):
        url = url.replace(prefix, "postgresql+psycopg://", 1)
engine = create_engine(url, pool_pre_ping=True)


def utcnow():
    return datetime.now(timezone.utc)


class Base(DeclarativeBase):
    pass


class Job(Base):
    __tablename__ = "jobs"
    __table_args__ = (CheckConstraint("application_stage IS NULL OR (has_applied AND application_stage IN ('interviewing','rejected'))"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    job_url: Mapped[str | None] = mapped_column(unique=True)
    identity_key: Mapped[str] = mapped_column(index=True)
    fallback_key: Mapped[str | None] = mapped_column(unique=True)
    position: Mapped[str]
    company: Mapped[str]
    industry: Mapped[str | None]
    role_type_raw: Mapped[str | None]
    role_category: Mapped[str]
    location: Mapped[str | None]
    work_model: Mapped[str]
    apply_by_raw: Mapped[str | None]
    apply_by_date: Mapped[date | None]
    salary_range: Mapped[str | None]
    summary: Mapped[str] = mapped_column(Text)
    source: Mapped[str]
    qualification_match: Mapped[str | None]
    career_relevance: Mapped[int | None]
    is_saved: Mapped[bool] = mapped_column(default=False)
    has_applied: Mapped[bool] = mapped_column(default=False)
    application_stage: Mapped[str | None]
    is_archived: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class IngestRun(Base):
    __tablename__ = "ingest_runs"
    id: Mapped[int] = mapped_column(primary_key=True)
    ran_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    source: Mapped[str]
    total_received: Mapped[int]
    added_count: Mapped[int]
    skipped_count: Mapped[int]


def database():
    with Session(engine) as session:
        yield session
