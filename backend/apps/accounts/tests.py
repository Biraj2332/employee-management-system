import pytest

pytestmark = pytest.mark.django_db


def test_login_returns_tokens(api_client, employee_user):
    res = api_client.post("/api/v1/auth/login/", {
        "email": "emp@test.np",
        "password": "Employee@12345",
    }, format="json")
    assert res.status_code == 200
    body = res.json()
    assert "access" in body and "refresh" in body
    assert body["user"]["email"] == "emp@test.np"


def test_me_requires_auth(api_client):
    res = api_client.get("/api/v1/auth/me/")
    assert res.status_code == 401


def test_me_authenticated(api_client, employee_user):
    api_client.force_authenticate(user=employee_user)
    res = api_client.get("/api/v1/auth/me/")
    assert res.status_code == 200
    assert res.json()["email"] == "emp@test.np"
