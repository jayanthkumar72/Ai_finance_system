from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_insights_endpoint():
    response = client.post("/api/insights", json={"month": 3, "year": 2026})
    assert response.status_code == 200
    assert "insight" in response.json()