import pytest

pytestmark = pytest.mark.django_db


def test_create_department(auth_client):
    res = auth_client.post("/api/v1/departments/", {
        "name": "QA", "code": "QA", "description": "Quality"
    }, format="json")
    assert res.status_code == 201, res.json()
    assert res.json()["code"] == "QA"


def test_list_departments_requires_auth(api_client):
    res = api_client.get("/api/v1/departments/")
    assert res.status_code == 401
