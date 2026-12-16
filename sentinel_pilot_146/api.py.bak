"""Core API module for Sentinel Pilot 146."""
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from typing import Dict, Any

app = FastAPI(
    title="Sentinel Pilot 146 API",
    description="AI/ML Developer Tools API",
    version="0.1.0"
)

@app.get("/health")
async def health_check() -> JSONResponse:
    """Health check endpoint.
    
    Returns:
        JSONResponse: Health status information.
    """
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
            "service": "sentinel-pilot-146",
            "version": "0.1.0"
        }
    )

@app.get("/")
async def root() -> JSONResponse:
    """Root endpoint.
    
    Returns:
        JSONResponse: Welcome message.
    """
    return JSONResponse(
        status_code=200,
        content={
            "message": "Sentinel Pilot 146 API is running",
            "version": "0.1.0"
        }
    )

@app.get("/about")
async def about() -> JSONResponse:
    """About endpoint.
    
    Returns:
        JSONResponse: About information including maintainer contact.
    """
    return JSONResponse(
        status_code=200,
        content={
            "maintainer": "Alan Vo",
            "website": "https://alanvo.net",
            "x_profile": "https://x.com/alanvoasi",
            "service": "sentinel-pilot-146",
            "version": "0.1.0"
        }
    )

@app.get("/seo/capabilities")
async def seo_capabilities() -> JSONResponse:
    """SEO capabilities endpoint.
    
    Returns:
        JSONResponse: Available SEO skills and capabilities.
    """
    return JSONResponse(
        status_code=200,
        content={
            "service": "sentinel-pilot-146",
            "capabilities": [
                "technical-seo",
                "ee-at-analysis",
                "schema-markup",
                "geo-aeo",
                "backlinks-analysis",
                "local-seo",
                "e-commerce-seo",
                "international-seo",
                "google-apis",
                "pdf-excel-reporting"
            ],
            "version": "0.1.0",
            "sub_skills_count": 26,
            "sub_agents_count": 19
        }
    )

@app.get("/seo/info")
async def seo_info() -> JSONResponse:
    """SEO info endpoint.
    
    Returns:
        JSONResponse: Detailed service information including version, 
        maintainer contact, and capability counts.
    """
    return JSONResponse(
        status_code=200,
        content={
            "service": "sentinel-pilot-146",
            "version": "0.1.0",
            "maintainer": {
                "name": "Alan Vo",
                "website": "https://alanvo.net",
                "x_profile": "https://x.com/alanvoasi"
            },
            "sub_skills_count": 26,
            "sub_agents_count": 19,
            "endpoints": [
                "/",
                "/health",
                "/about",
                "/seo/capabilities",
                "/seo/info"
            ]
        }
    )

@app.get("/seo/skills")
async def seo_skills() -> JSONResponse:
    """SEO skills detail endpoint.
    
    Returns:
        JSONResponse: Detailed sub-skill information including categories,
        counts, and descriptions for all 26 sub-skills across 19 sub-agents.
    """
    return JSONResponse(
        status_code=200,
        content={
            "service": "sentinel-pilot-146",
            "version": "0.1.0",
            "sub_skills_count": 26,
            "sub_agents_count": 19,
            "skills": [
                {
                    "id": "technical-seo",
                    "name": "Technical SEO",
                    "category": "technical",
                    "description": "Site architecture, crawlability, indexability, and performance optimization"
                },
                {
                    "id": "ee-at-analysis",
                    "name": "E-E-A-T Analysis",
                    "category": "ee-at",
                    "description": "Experience, Expertise, Authoritativeness, and Trustworthiness assessment"
                },
                {
                    "id": "schema-markup",
                    "name": "Schema Markup",
                    "category": "technical",
                    "description": "Structured data implementation and optimization"
                },
                {
                    "id": "geo-aeo",
                    "name": "GEO/AEO",
                    "category": "geo-aeo",
                    "description": "Generative Engine Optimization and AI Engine Optimization"
                },
                {
                    "id": "backlinks-analysis",
                    "name": "Backlinks Analysis",
                    "category": "backlinks",
                    "description": "Backlink profile analysis and link building opportunities"
                },
                {
                    "id": "local-seo",
                    "name": "Local SEO",
                    "category": "local",
                    "description": "Google Business Profile, local citations, and map optimization"
                },
                {
                    "id": "e-commerce-seo",
                    "name": "E-commerce SEO",
                    "category": "e-commerce",
                    "description": "Product optimization, catalog SEO, and marketplace integration"
                },
                {
                    "id": "international-seo",
                    "name": "International SEO",
                    "category": "international",
                    "description": "Hreflang, multi-regional targeting, and locale optimization"
                },
                {
                    "id": "google-apis",
                    "name": "Google APIs",
                    "category": "integrations",
                    "description": "Direct integration with Google Search Console, Analytics, and other APIs"
                },
                {
                    "id": "pdf-excel-reporting",
                    "name": "PDF/Excel Reporting",
                    "category": "reporting",
                    "description": "Structured reporting in PDF and Excel formats with actionable insights"
                }
            ]
        }
    )
