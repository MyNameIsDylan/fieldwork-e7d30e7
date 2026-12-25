import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app import main
from app.models import Base, IngestRun, Job, database

KEY = {"X-Ingest-API-Key": "test-key"}
HX = {"HX-Request": "true"}
DATA = {"source": "Demo", "jobs": [
    {"position": "Alpha", "company": "Fiction Lab", "role_type_raw": "Summer Internship",
     "location": "Queens", "apply_by_raw": "12/01/2027", "job_url": "https://example.org/a"},
    {"position": "Beta", "company": "Imagined Lab", "summary": "Single cell", "apply_by_raw": "ongoing"},
    {"position": "Gamma", "company": "Synthetic Lab", "industry": "Biology", "apply_by_raw": "May 10, 2027"}]}


@pytest.fixture
def board(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path}/test.db")
    monkeypatch.setattr(main, "engine", engine)
    monkeypatch.setenv("INGEST_API_KEY", "test-key")
    monkeypatch.delenv("APP_PASSWORD", raising=False)

    def sessions():
        with Session(engine) as db:
            yield db

    main.app.dependency_overrides[database] = sessions
    with TestClient(main.app) as client:
        yield client, engine
    main.app.dependency_overrides.clear()
    engine.dispose()


def ingest(c, data=DATA):
    return c.post("/api/ingest/batch", headers=KEY, json=data)


def track(c, action, value):
    return c.post("/jobs/1/track", data={"action": action, "value": value}, headers=HX)


def test_auth(board, monkeypatch):
    c, _ = board
    assert c.get("/").status_code == 200
    monkeypatch.setenv("APP_PASSWORD", "test pass")
    assert c.get("/", follow_redirects=False).headers["location"] == "/login"
    assert c.post("/login", data={"password":"wrong"}).status_code == 401
    response = c.post("/login", data={"password":"test pass"}, follow_redirects=False)
    assert "httponly" in response.headers["set-cookie"].lower()
    assert "Job board" in c.get("/").text
    c.post("/logout")
    assert c.get("/").url.path == "/login"


def test_ingest(board, monkeypatch):
    c, engine = board
    for headers in ({}, {"X-Ingest-API-Key":"bad"}):
        assert c.post("/api/ingest/batch", json=DATA, headers=headers).status_code == 401
    assert ingest(c).json() == {"received":3,"added":3,"skipped":0}
    track(c, "is_saved", "true")
    assert ingest(c).json() == {"received":3,"added":0,"skipped":3}
    assert ingest(c, {"source":"Demo","jobs":[{"position":"Renamed", "company":"Different", "job_url":"https://example.org/a"}]}).json()["skipped"] == 1
    assert ingest(c, {"source":"Demo","jobs":[{"position":" ALPHA ", "company":"fiction  lab"}]}).json()["skipped"] == 1
    with Session(engine) as db:
        assert db.get(Job, 1).is_saved
        assert db.get(Job, 1).role_category == "Internship"
        assert [r.added_count for r in db.scalars(select(IngestRun).order_by(IngestRun.id))] == [3,0,0,0]
    monkeypatch.delenv("INGEST_API_KEY")
    assert ingest(c).status_code == 401


def test_tracking(board):
    c, engine = board
    ingest(c)
    for stage in ("interviewing","rejected"):
        assert track(c, "application_stage", stage).status_code == 400
    assert "Interviewing" in track(c,"has_applied","true").text
    for stage in ("interviewing","rejected"):
        assert track(c,"application_stage",stage).status_code == 200
        with Session(engine) as db:
            assert db.get(Job,1).application_stage == stage
    assert "Interviewing" not in track(c,"has_applied","false").text
    with Session(engine) as db:
        assert db.get(Job,1).application_stage is None


def test_filters(board):
    c, _ = board
    ingest(c)
    def results(**params):
        return c.get("/",params=params,headers=HX).text
    assert results().index(">Gamma<") < results().index(">Beta<") < results().index(">Alpha<")
    early = results(sort="deadline")
    assert early.index(">Gamma<") < early.index(">Alpha<") < early.index(">Beta<")
    for keyword, position in (("queens","Alpha"),("cell","Beta"),("biology","Gamma"),("Imagined","Beta"),("alpha","Alpha")):
        assert position in results(q=keyword) and results(q=keyword).count("<article>") == 1
    assert results(role="Internship").count("<article>") == 1
    track(c,"is_saved","true")
    track(c,"has_applied","true")
    for view in ("saved","applied"):
        assert results(view=view).count("<article>") == 1
    assert ">Alpha<" not in results(hide_saved="on")
    assert ">Alpha<" not in track(c,"is_archived","true").text
    assert "Restore" in results(view="archived")
    assert ">Alpha<" in track(c,"is_archived","false").text


def test_manual_and_render(board):
    c, _ = board
    data = {"position":"Demo role","company":"Demo lab","job_url":"https://example.org/demo"}
    assert "Job added." in c.post("/jobs/manual",data=data).text
    page = c.post("/jobs/manual",data=data).text
    assert "already on your board" in page
    assert 'target="_blank" rel="noopener noreferrer"' in page
    assert c.post("/jobs/manual",data=dict(data,job_url="javascript:evil")).status_code == 422
    htmx = c.post("/jobs/manual", data={"position":"HTMX role", "company":"HTMX lab"}, headers=HX)
    assert htmx.status_code == 200
    assert "HTMX role" in htmx.text
    assert c.get("/static/htmx.min.js").status_code == 200
