from document_summarizer.api import MAX_TEXT_CHARS, app
from fastapi.testclient import TestClient

client = TestClient(app)

BODY = (
    "The team decided to ship on Friday. "
    "Action item: Ana will update the dashboard by Thursday. "
    "Risk: the CDN vendor might raise prices."
)


def test_healthz():
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_summarize_happy_path():
    r = client.post("/v1/summarize", json={"text": BODY, "max_sentences": 2})
    assert r.status_code == 200
    data = r.json()
    assert data["engine"].startswith("deterministic")
    assert any("ship on Friday" in d["text"] for d in data["decisions"])
    assert any("dashboard" in a["text"] for a in data["action_items"])


def test_empty_text_rejected():
    r = client.post("/v1/summarize", json={"text": ""})
    assert r.status_code == 422


def test_too_long_text_rejected():
    r = client.post("/v1/summarize", json={"text": "x" * (MAX_TEXT_CHARS + 1)})
    assert r.status_code == 422


def test_max_sentences_bounds_enforced():
    r = client.post("/v1/summarize", json={"text": BODY, "max_sentences": 0})
    assert r.status_code == 422
    r = client.post("/v1/summarize", json={"text": BODY, "max_sentences": 21})
    assert r.status_code == 422
