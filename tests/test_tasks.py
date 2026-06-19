import uuid

CREATE_URL = "/api/v1/tasks"


def test_create_task_minimal_applies_defaults(client):
    resp = client.post(CREATE_URL, json={"title": "Write report"})
    assert resp.status_code == 201

    body = resp.json()
    assert body["title"] == "Write report"
    assert body["description"] is None
    assert body["status"] == "todo"
    assert body["priority"] == "low"
    # id is a server-generated UUID
    uuid.UUID(body["id"])
    assert body["created_at"] is not None
    assert body["updated_at"] is not None


def test_create_task_with_explicit_fields(client):
    payload = {
        "title": "Ship feature",
        "description": "the important one",
        "status": "in_progress",
        "priority": "high",
    }
    resp = client.post(CREATE_URL, json=payload)
    assert resp.status_code == 201

    body = resp.json()
    assert body["description"] == "the important one"
    assert body["status"] == "in_progress"
    assert body["priority"] == "high"


def test_create_task_missing_title_is_422(client):
    resp = client.post(CREATE_URL, json={"description": "no title"})
    assert resp.status_code == 422


def test_create_task_empty_title_is_422(client):
    resp = client.post(CREATE_URL, json={"title": ""})
    assert resp.status_code == 422


def test_create_task_title_too_long_is_422(client):
    resp = client.post(CREATE_URL, json={"title": "x" * 101})
    assert resp.status_code == 422


def test_create_task_invalid_status_is_422(client):
    resp = client.post(CREATE_URL, json={"title": "ok", "status": "nope"})
    assert resp.status_code == 422
