"""Test SEO info endpoint."""
import pytest
from fastapi.testclient import TestClient
from sentinel_pilot_146.api import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


def test_seo_info_endpoint(client):
    """Test SEO info endpoint."""
    response = client.get("/seo/info")
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["service"] == "sentinel-pilot-146"
    assert data["version"] == "0.1.0"
    assert "maintainer" in data
    assert data["maintainer"]["name"] == "Alan Vo"
    assert data["maintainer"]["website"] == "https://alanvo.net"
    assert data["maintainer"]["x_profile"] == "https://x.com/alanvoasi"
    assert data["sub_skills_count"] == 26
    assert data["sub_agents_count"] == 19
    assert "endpoints" in data
    assert isinstance(data["endpoints"], list)
    assert len(data["endpoints"]) > 0
