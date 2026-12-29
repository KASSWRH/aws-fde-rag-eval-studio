import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health():
    assert client.get("/health").json()=={"status":"ok"}
def test_evaluate_endpoint():
    r=client.post("/api/evaluate", json={"k":3})
    assert r.status_code==200
    assert r.json()["summary"]["total"]==4
