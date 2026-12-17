import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="module")
def c():
    with TestClient(app) as client:
        yield client


def test_crud_persists(c):
    tid = c.post("/tasks", json={"title": "Backup database", "assignee": "Asha"}).json()["id"]
    assert c.get(f"/tasks/{tid}").json()["assignee"] == "Asha"
    assert c.patch(f"/tasks/{tid}", json={"status": "done"}).json()["status"] == "done"
    assert c.delete(f"/tasks/{tid}").status_code == 204
    assert c.get(f"/tasks/{tid}").status_code == 404


def test_search_filter_paginate(c):
    for t in ("Alpha job", "Beta job", "Gamma run"):
        c.post("/tasks", json={"title": t, "assignee": "Ravi"})
    assert len(c.get("/tasks?q=job&assignee=Ravi").json()) >= 2
    assert len(c.get("/tasks?limit=1").json()) == 1


def test_stats(c):
    c.post("/tasks", json={"title": "Stats task", "status": "in_progress"})
    assert c.get("/tasks/stats").json()["in_progress"] >= 1


def test_validation(c):
    assert c.post("/tasks", json={"title": "x"}).status_code == 422
