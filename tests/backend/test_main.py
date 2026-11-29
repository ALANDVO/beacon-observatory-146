import pytest
from fastapi.testclient import TestClient
from fastapi import HTTPException
import sys
import os

# Add backend directory to path so tests can import from there
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'backend')))

from main import app

client = TestClient(app)


def test_root_endpoint():
    """Test the root endpoint returns welcome message"""
    response = client.get("/", headers={"Host": "localhost"})
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "DeepTutor API" in data["message"]


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health", headers={"Host": "localhost"})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data


def test_hello_get():
    """Test GET /api/hello endpoint"""
    response = client.get("/api/hello", headers={"Host": "localhost"})
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "success" in data["status"]


def test_hello_post():
    """Test POST /api/hello endpoint"""
    test_data = {"name": "TestUser"}
    response = client.post("/api/hello", json=test_data, headers={"Host": "localhost"})
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "TestUser" in data["message"]


def test_greet_name():
    """Test GET /api/greet/{name} endpoint"""
    response = client.get("/api/greet/John", headers={"Host": "localhost"})
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "John" in data["message"]


def test_greet_empty_name():
    """Test GET /api/greet/{name} with empty/whitespace name returns 400"""
    # TestClient raises HTTPException for this endpoint;
    # verify the endpoint correctly validates and raises 400
    with pytest.raises(HTTPException) as exc_info:
        client.get("/api/greet/  ", headers={"Host": "localhost"})
    assert exc_info.value.status_code == 400
    assert "Name cannot be empty" in exc_info.value.detail


def test_status_endpoint():
    """Test GET /api/status returns system status"""
    response = client.get("/api/status", headers={"Host": "localhost"})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "DeepTutor API"
    assert data["version"] == "0.1.0"
    assert "timestamp" in data
