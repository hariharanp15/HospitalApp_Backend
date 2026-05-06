from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register():
    response = client.post("/auth/register", json={
        "email": "test@gmail.com",
        "password": "1234",
        "role": "patient"
    })
    assert response.status_code == 200


def test_login():
    res = client.post("/auth/login", json={
        "email": "test@gmail.com",
        "password": "1234"
    })
    assert res.status_code == 200