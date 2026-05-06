from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ✅ Test home/login API
def test_login():

    response = client.post(
        "/login",
        json={
            "email": "admin@gmail.com",
            "password": "admin123"
        }
    )

    assert response.status_code == 200


# ✅ Test invalid login
def test_invalid_login():

    response = client.post(
        "/login",
        json={
            "email": "wrong@gmail.com",
            "password": "wrong"
        }
    )

    assert response.status_code == 400


# ✅ Test get appointments API
def test_get_appointments():

    response = client.get("/appointments")

    assert response.status_code == 200