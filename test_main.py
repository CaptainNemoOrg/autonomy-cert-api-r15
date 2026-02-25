"""Unit tests for the certification API."""

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_certification():
    """Test creating a certification."""
    response = client.post(
        "/certifications",
        json={"name": "Test Cert", "description": "Test description", "status": "pending"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["name"] == "Test Cert"
    assert data["description"] == "Test description"
    assert data["status"] == "pending"


def test_get_certification():
    """Test getting a certification by ID."""
    # First create one
    create_response = client.post(
        "/certifications",
        json={"name": "Get Test", "status": "active"}
    )
    cert_id = create_response.json()["id"]

    # Then retrieve it
    response = client.get(f"/certifications/{cert_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == cert_id
    assert data["name"] == "Get Test"
    assert data["status"] == "active"


def test_get_certification_not_found():
    """Test getting a non-existent certification."""
    response = client.get("/certifications/nonexistent")
    assert response.status_code == 404
    assert response.json()["detail"] == "Certification not found"