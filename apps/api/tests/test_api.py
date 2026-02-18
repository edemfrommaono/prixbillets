
import os
import sys
from fastapi.testclient import TestClient

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from apps.api.main import app

import pytest
from fastapi.testclient import TestClient

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from apps.api.main import app

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    # Health check is wrapped by middleware
    assert response.json()["data"] == {"status": "ok", "version": "0.1.0"}

def test_public_countries(client):
    response = client.get("/public/countries")
    assert response.status_code == 200
    data = response.json()
    # Check standard response wrapper
    assert "data" in data
    assert "meta" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) >= 15 # We seeded 15

def test_admin_login_and_protected_route(client):
    # Login
    response = client.post(
        "/admin/login",
        data={"username": "admin@example.com", "password": "admin"}
    )
    assert response.status_code == 200
    token_data = response.json()
    assert "access_token" in token_data
    token = token_data["access_token"]
    
    # Access protected route
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/admin/items/pending", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert isinstance(data["data"], list)

def test_admin_login_fail(client):
    response = client.post(
        "/admin/login",
        data={"username": "admin@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
