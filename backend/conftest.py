"""conftest exposes pytest fixtures shared across the test suite."""
from __future__ import annotations

import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from apps.common.permissions import Roles

User = get_user_model()


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.fixture
def admin_user(db):
    return User.objects.create_superuser(
        email="admin@test.np", password="Admin@12345",
        first_name="Test", last_name="Admin",
    )


@pytest.fixture
def employee_user(db):
    return User.objects.create_user(
        email="emp@test.np", password="Employee@12345",
        first_name="Aarav", last_name="Shrestha", role=Roles.EMPLOYEE,
    )


@pytest.fixture
def auth_client(api_client, admin_user):
    api_client.force_authenticate(user=admin_user)
    return api_client
