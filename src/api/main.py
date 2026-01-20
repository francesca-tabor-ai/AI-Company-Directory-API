"""
AI Company Directory API - Main Application
FastAPI-based REST API for AI company data
"""

import os
from datetime import datetime
from typing import List, Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from src.models.company import (
    Company,
    CompanySearchQuery,
    CompanySearchResponse,
    CompanyCategory,
    HealthCheck
)
from src.utils.data_manager import DataManager
from src.utils.visibility_scorer import calculate_visibility_score

# Load environment variables
load_dotenv()

# Initialize data manager
data_manager = DataManager()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    print("🚀 AI Company Directory API starting up...")
    await data_manager.initialize()
    print(f"✅ Loaded {await data_manager.count()} companies")
    
    yield
    
    # Shutdown
    print("👋 API shutting down...")
    await data_manager.close()


# Create FastAPI app
app = FastAPI(
    title=os.getenv("API_TITLE", "AI Company Directory API"),
    description="The most comprehensive AI company database API",
    version=os.getenv("API_VERSION", "1.0.0"),
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=eval(os.getenv("CORS_ORIGINS", '["*"]')),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================
# Health Check & Root Endpoints
# ============================================

@app.get("/", tags=["Root"])
async def root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to AI Company Directory API",
        "version": "1.0.0",
        "documentation": "/docs",
        "github": "https://github.com/francesca-tabor-ai/AI-Company-Directory-API"
    }


@app.get("/health", response_model=HealthCheck, tags=["Health"])
async def health_check():
    """API health check endpoint"""
    total_companies = await data_manager.count()
    
    return HealthCheck(
        status="healthy",
        timestamp=datetime.utcnow(),
        version=os.getenv("API_VERSION", "1.0.0"),
        database_connected=True,
        total_companies=total_companies
    )


# ============================================
# Company Endpoints
# ============================================

@app.get("/api/v1/companies/search", response_model=CompanySearchResponse, tags=["Companies"])
async def search_companies(
    q: Optional[str] = Query(None, description="Search term (company name, description, etc.)"),
    category: Optional[CompanyCategory] = Query(None, description="Filter by category"),
    min_funding: Optional[float] = Query(None, description="Minimum total funding in USD"),
    founded_after: Optional[int] = Query(None, description="Founded after year"),
    min_visibility_score: Optional[int] = Query(None, ge=0, le=100, description="Minimum visibility score"),
    limit: int = Query(10, ge=1, le=100, description="Number of results"),
    offset: int = Query(0, ge=0, description="Pagination offset")
):
    """
    Search for AI companies with various filters
    
    **Example queries:**
    - `/api/v1/companies/search?q=chatbot&limit=5`
    - `/api/v1/companies/search?category=LLM&min_funding=1000000`
    - `/api/v1/companies/search?founded_after=2020&min_visibility_score=80`
    """
    
    filters = {
        "q": q,
        "category": category,
        "min_funding": min_funding,
        "founded_after": founded_after,
        "min_visibility_score": min_visibility_score,
    }
    
    # Remove None values
    filters = {k: v for k, v in filters.items() if v is not None}
    
    results = await data_manager.search(filters, limit=limit, offset=offset)
    total = await data_manager.count_filtered(filters)
    
    return CompanySearchResponse(
        total=total,
        limit=limit,
        offset=offset,
        results=results
    )


@app.get("/api/v1/companies/{company_id}", response_model=Company, tags=["Companies"])
async def get_company(company_id: str):
    """
    Get detailed information about a specific company
    
    **Example:** `/api/v1/companies/comp_12345`
    """
    company = await data_manager.get_by_id(company_id)
    
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with ID '{company_id}' not found"
        )
    
    return company


@app.get("/api/v1/companies/category/{category}", response_model=List[Company], tags=["Companies"])
async def get_companies_by_category(
    category: CompanyCategory,
    limit: int = Query(20, ge=1, le=100)
):
    """
    Get companies by category
    
    **Categories:**
    - LLM, Computer Vision, NLP, Chatbot, etc.
    
    **Example:** `/api/v1/companies/category/LLM?limit=10`
    """
    results = await data_manager.filter_by_category(category, limit=limit)
    return results


@app.get("/api/v1/companies/trending", response_model=List[Company], tags=["Companies"])
async def get_trending_companies(
    days: int = Query(7, ge=1, le=90, description="Look back period in days"),
    limit: int = Query(10, ge=1, le=50)
):
    """
    Get trending companies (recently updated or high visibility)
    
    **Example:** `/api/v1/companies/trending?days=30&limit=20`
    """
    results = await data_manager.get_trending(days=days, limit=limit)
    return results


@app.get("/api/v1/companies/recent", response_model=List[Company], tags=["Companies"])
async def get_recent_companies(
    limit: int = Query(20, ge=1, le=100)
):
    """
    Get recently added companies
    
    **Example:** `/api/v1/companies/recent?limit=50`
    """
    results = await data_manager.get_recent(limit=limit)
    return results


# ============================================
# Advanced Endpoints
# ============================================

@app.get("/api/v1/companies/{company_id}/visibility-score", tags=["Advanced"])
async def get_visibility_score(company_id: str):
    """
    Get AI visibility score for a company
    
    Shows how discoverable the company is across AI platforms:
    - ChatGPT, Claude, Perplexity, Gemini, etc.
    """
    company = await data_manager.get_by_id(company_id)
    
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with ID '{company_id}' not found"
        )
    
    # Calculate fresh visibility score if needed
    if not company.visibility_score:
        score = await calculate_visibility_score(company)
        company.visibility_score = score
        await data_manager.update(company)
    
    return company.visibility_score


@app.get("/api/v1/companies/{company_id}/funding", tags=["Advanced"])
async def get_funding_details(company_id: str):
    """Get detailed funding information for a company"""
    company = await data_manager.get_by_id(company_id)
    
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with ID '{company_id}' not found"
        )
    
    if not company.funding:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No funding data available for this company"
        )
    
    return company.funding


@app.post("/api/v1/companies/compare", tags=["Advanced"])
async def compare_companies(company_ids: List[str]):
    """
    Compare multiple companies side-by-side
    
    **Request body example:**
    ```json
    {
      "company_ids": ["comp_123", "comp_456", "comp_789"]
    }
    ```
    """
    if len(company_ids) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least 2 company IDs required for comparison"
        )
    
    if len(company_ids) > 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Maximum 10 companies can be compared at once"
        )
    
    companies = []
    for cid in company_ids:
        company = await data_manager.get_by_id(cid)
        if company:
            companies.append(company)
    
    if not companies:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="None of the specified companies were found"
        )
    
    return {
        "total_compared": len(companies),
        "companies": companies
    }


# ============================================
# Statistics Endpoints
# ============================================

@app.get("/api/v1/stats/overview", tags=["Statistics"])
async def get_stats_overview():
    """Get overview statistics of the database"""
    total = await data_manager.count()
    categories = await data_manager.get_category_distribution()
    
    return {
        "total_companies": total,
        "categories": categories,
        "last_updated": datetime.utcnow(),
        "data_sources": [
            "ProductHunt",
            "Futurepedia",
            "There's An AI For That",
            "AI Tools Directory",
            "G2",
            "Capterra"
        ]
    }


# ============================================
# Error Handlers
# ============================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
            "timestamp": datetime.utcnow().isoformat()
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """General exception handler"""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc),
            "timestamp": datetime.utcnow().isoformat()
        }
    )


# ============================================
# Run Server
# ============================================

if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8000))
    
    print(f"🚀 Starting AI Company Directory API on http://{host}:{port}")
    print(f"📚 Documentation available at http://{host}:{port}/docs")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )
