"""Core API module for Sentinel Pilot 146."""
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from typing import Dict, Any
import time

# Version constant
VERSION = "0.1.0"

# Runtime tracking
_start_time = time.time()
_request_count = 0

app = FastAPI(
    title="Sentinel Pilot 146 API",
    description="AI/ML Developer Tools API",
    version=VERSION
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
            "version": VERSION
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
            "version": VERSION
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
            "version": VERSION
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
            "version": VERSION,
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
            "version": VERSION,
            "maintainer": {
                "name": "Alan Vo",
                "website": "https://alanvo.net",
                "x_profile": "https://x.com/alanvoasi"
            },
            "sub_skills_count": 26,
            "sub_agents_count": 19,
            "endpoints": ["/", "/health", "/about", "/seo/capabilities", "/seo/info"]
        }
    )

@app.get("/seo/status")
async def seo_status() -> JSONResponse:
    """SEO status endpoint.
    
    Returns:
        JSONResponse: Runtime status including uptime, request count, and service version.
    """
    global _request_count
    _request_count += 1
    uptime = time.time() - _start_time
    return JSONResponse(
        status_code=200,
        content={
            "service": "sentinel-pilot-146",
            "version": VERSION,
            "uptime_seconds": round(uptime, 2),
            "total_requests": _request_count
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
            "version": VERSION,
            "sub_skills_count": 26,
            "sub_agents_count": 19,
            "skills": [
                {"id": "technical-seo", "name": "Technical SEO", "category": "technical", "description": "Site architecture, crawlability, indexability, and performance optimization"},
                {"id": "ee-at-analysis", "name": "E-E-A-T Analysis", "category": "ee-at", "description": "Experience, Expertise, Authoritativeness, and Trustworthiness assessment"},
                {"id": "schema-markup", "name": "Schema Markup", "category": "technical", "description": "Structured data implementation and optimization"},
                {"id": "geo-aeo", "name": "GEO/AEO", "category": "geo-aeo", "description": "Generative Engine Optimization and AI Engine Optimization"},
                {"id": "backlinks-analysis", "name": "Backlinks Analysis", "category": "backlinks", "description": "Backlink profile analysis and evaluation"},
                {"id": "local-seo", "name": "Local SEO", "category": "local", "description": "Local search optimization and business listings"},
                {"id": "e-commerce-seo", "name": "E-commerce SEO", "category": "e-commerce", "description": "Product and catalog optimization for online stores"},
                {"id": "international-seo", "name": "International SEO", "category": "international", "description": "Multi-region and multilingual SEO strategies"},
                {"id": "google-apis", "name": "Google APIs", "category": "google", "description": "Google Search Console and Analytics integration"},
                {"id": "pdf-excel-reporting", "name": "PDF/Excel Reporting", "category": "reporting", "description": "Generate PDF and Excel reports for SEO audit results"}
            ]
        }
    )
