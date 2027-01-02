"""Test SEO status endpoint."""
import pytest
from fastapi.testclient import TestClient
from sentinel_pilot_146.api import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


def test_seo_status_endpoint(client):
    """Test SEO status endpoint."""
    response = client.get("/seo/status")
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["service"] == "sentinel-pilot-146"
    assert data["version"] == "0.1.0"
    assert "uptime_seconds" in data
    assert isinstance(data["uptime_seconds"], (int, float))
    assert "total_requests" in data
    assert isinstance(data["total_requests"], int)
    assert data["total_requests"] >= 1
