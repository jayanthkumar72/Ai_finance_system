from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_transaction():
    payload = {
        "title": "Salary March",
        "amount": 50000,
        "type": "income",
        "category": "salary",
        "transaction_date": "2026-03-01",
        "notes": "Monthly salary"
    }

    response = client.post("/api/transactions", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Salary March"
    assert data["type"] == "income"