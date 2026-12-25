# Fieldwork

A personal job board for browsing listings, saving leads and tracking applications. The seed contains eight fictional NYC-area roles with example.org links and deadlines relative to seed day.

## Local startup

From the extracted fieldwork directory, using Python 3.11+ and a POSIX shell:

```sh
python3 -m venv .venv && . .venv/bin/activate && python -m pip install -r requirements.txt
python -m scripts.seed_demo
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/. Run `pytest -q` in the activated environment. Tests use temporary SQLite databases. SQLite 3.35+ is required.

## Configuration

Copy .env.example to .env and restart the server after editing. DATABASE_URL defaults to sqlite:///./dev.db. Empty APP_PASSWORD opens the dashboard locally. To enable login, set APP_PASSWORD and a persistent random SESSION_SECRET. Generate each secret independently with `python -c 'import secrets; print(secrets.token_urlsafe(32))'`. Login sets a signed HttpOnly cookie. Set COOKIE_SECURE=1 behind HTTPS. INGEST_API_KEY must be set for scraper requests even with login disabled.

## Scraper contract

POST /api/ingest/batch accepts a source and up to 1,000 jobs. Each job requires position and company. Optional fields are job_url (http/https), industry, role_type_raw, location, work_model (Onsite, Hybrid, Remote, Unknown), apply_by_raw, apply_by_date (ISO date), salary_range, summary (1–3 short sentences, up to 700 characters), qualification_match and career_relevance (1–5). An explicit date takes priority. Supported raw dates include ISO, MM/DD/YYYY and English month names followed by day and year. Other deadline text stays visible.

URL identifies a listing. When either listing lacks a URL, the fallback uses position and company with case folding and whitespace normalization. Duplicate imports skip the listing and retain personal tracking. Each successful batch records its totals, including fully duplicate batches. The board counts active, unarchived listings.

With the server configured, export the same INGEST_API_KEY in the calling shell and run:

```sh
curl -fsS http://127.0.0.1:8000/api/ingest/batch \
  -H "X-Ingest-API-Key: $INGEST_API_KEY" -H 'Content-Type: application/json' \
  -d '{"source":"Demo pipeline","jobs":[{"position":"Data Curator","company":"Fictional Lab","summary":"Curate synthetic research datasets."}]}'
```

Observed first response: `{"received":1,"added":1,"skipped":0}`. Running `python scripts/push_sample.py` posted the same payload and returned `{"received":1,"added":0,"skipped":1}`.

## Render and Neon

1. Create a Neon PostgreSQL database and copy its connection string, retaining TLS options. [Neon connection guide](https://neon.com/docs/connect/connect-from-any-app)
2. Place the project files at the root of your Git repository and select that repository in a new Render Blueprint. The included render.yaml requests the free Docker web service. [Render Blueprint reference](https://render.com/docs/blueprint-spec)
3. Supply the Neon URL as DATABASE_URL and set APP_PASSWORD when prompted. Render generates SESSION_SECRET and INGEST_API_KEY. Give the scraper the ingest key and the HTTPS endpoint. The service runs as a non-root user, listens on PORT, and creates the two tables on startup. The app accepts postgresql:// or postgres:// URLs and uses psycopg 3. Seed data is opt-in.

## Windows • VS Code and PowerShell

Install Git for Windows, GitHub CLI, Python 3.11 or newer with the Windows Python launcher, and VS Code. Save the supplied fieldwork.bundle in Downloads. From a PowerShell terminal in the directory where you keep projects:

```powershell
git clone -b main "$HOME\Downloads\fieldwork.bundle" fieldwork-job-dashboard
cd fieldwork-job-dashboard
git remote remove origin
gh auth login --hostname github.com --web --git-protocol https
gh api user --jq .login
gh auth setup-git
gh repo create fieldwork-job-dashboard --private --source=. --remote=origin --push
gh repo view --json url,visibility,defaultBranchRef
git rev-parse HEAD
git ls-remote origin refs/heads/main
code .
```

Confirm the printed account is yours before creating the repository. The visibility should be PRIVATE, the default branch main, and the last two hashes identical.

In the VS Code PowerShell terminal, run:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m scripts.seed_demo
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/ on the same PC. Ctrl+C stops the server. For local edits, install OpenAI’s Codex extension in VS Code, open its sidebar, sign in, and start a local task with this folder open.
