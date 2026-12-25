# AGENTS.md — Personal Job Aggregator Dashboard (v1 Demo)

## Project Overview
A minimal, single-user job aggregator web app built with FastAPI, Jinja2, HTMX, and Tailwind CSS.
It receives scraped job batches from an external Python pipeline via a single authenticated POST endpoint and renders them as filterable, trackable job cards.

## Tech Stack (Strict)
- **Backend:** Python 3.11+, FastAPI, Jinja2, SQLAlchemy 2.0 (sync), Pydantic v2.
- **Frontend:** HTMX 2.x + Tailwind CSS (via CDN). Zero Node.js, zero React, zero build step.
- **Database:** SQLite locally (`sqlite:///./dev.db`) and PostgreSQL in production via `DATABASE_URL` (Neon/Render). Use `Base.metadata.create_all()` on startup—do not add Alembic for v1.
- **Auth:** Single-password cookie gate controlled by `APP_PASSWORD` env var. If `APP_PASSWORD` is empty, bypass login for effortless local dev.

## Core Engineering Rules
1. **Keep It Simple:** No user accounts, no registration, no invite codes, no email sending, no multi-tenant tables. Store tracking fields directly on the `jobs` table.
2. **Aggregator, Not a Mirror:** Display structured metadata + a concise 1–3 sentence summary and link directly out to `job_url` in a new tab.
3. **Server-Side State Machine:** Enforce on the backend that `application_stage` (`interviewing` or `rejected`) can ONLY be set when `has_applied == True`, and automatically resets to `None` if `has_applied` is toggled to `False`.
4. **Clean Structure:** Keep routes separated (`app/routes/jobs.py`, `app/routes/ingest.py`, `app/routes/auth.py`), models in `app/models.py`, and HTMX card/list fragments in `app/templates/partials/`.

## Verification Commands
Run before finishing:
- `pytest -q` (all tests must pass)
- `uvicorn app.main:app --reload` (verify clean startup and zero template/import errors)