"""Test SEO skills detail endpoint."""
import pytest
from fastapi.testclient import TestClient
from sentinel_pilot_146.api import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


def test_seo_skills_endpoint(client):
    """Test SEO skills detail endpoint."""
    response = client.get("/seo/skills")
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["service"] == "sentinel-pilot-146"
    assert data["version"] == "0.1.0"
    assert data["sub_skills_count"] == 26
    assert data["sub_agents_count"] == 19
    assert "skills" in data
    assert isinstance(data["skills"], list)
    assert len(data["skills"]) > 0
    
    # Verify all skills have required fields
    for skill in data["skills"]:
        assert "id" in skill, f"Skill missing 'id': {skill}"
        assert "name" in skill, f"Skill missing 'name': {skill}"
        assert "category" in skill, f"Skill missing 'category': {skill}"
        assert "description" in skill, f"Skill missing 'description': {skill}"
    
    # Verify all expected capability IDs are present
    skill_ids = {skill["id"] for skill in data["skills"]}
    expected_ids = {
        "technical-seo",
        "ee-at-analysis",
        "schema-markup",
        "geo-aeo",
        "backlinks-analysis",
        "local-seo",
        "e-commerce-seo",
        "international-seo",
        "google-apis",
        "pdf-excel-reporting",
    }
    assert skill_ids == expected_ids, f"Missing skills: {expected_ids - skill_ids}, extra: {skill_ids - expected_ids}"
