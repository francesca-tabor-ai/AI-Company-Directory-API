"""
Data models for AI Company Directory API
Uses Pydantic for validation and serialization
"""

from datetime import datetime
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, HttpUrl, Field, field_validator
from enum import Enum


class CompanyCategory(str, Enum):
    """AI Company Categories"""
    LLM = "LLM"
    COMPUTER_VISION = "Computer Vision"
    NLP = "NLP"
    MACHINE_LEARNING = "Machine Learning"
    ROBOTICS = "Robotics"
    AUTOMATION = "Automation"
    DATA_ANALYTICS = "Data Analytics"
    RESEARCH_LAB = "Research Lab"
    API_PROVIDER = "API Provider"
    CHATBOT = "Chatbot"
    IMAGE_GENERATION = "Image Generation"
    VIDEO_GENERATION = "Video Generation"
    AUDIO = "Audio"
    CODE_ASSISTANT = "Code Assistant"
    PRODUCTIVITY = "Productivity"
    MARKETING = "Marketing"
    SALES = "Sales"
    CUSTOMER_SUPPORT = "Customer Support"
    HEALTHCARE = "Healthcare"
    FINANCE = "Finance"
    EDUCATION = "Education"
    OTHER = "Other"


class FundingRound(str, Enum):
    """Funding round types"""
    PRE_SEED = "Pre-Seed"
    SEED = "Seed"
    SERIES_A = "Series A"
    SERIES_B = "Series B"
    SERIES_C = "Series C"
    SERIES_D = "Series D"
    SERIES_E = "Series E"
    SERIES_F = "Series F"
    ACQUISITION = "Acquisition"
    IPO = "IPO"
    UNKNOWN = "Unknown"


class TeamSize(str, Enum):
    """Company team size ranges"""
    SOLO = "1"
    SMALL = "2-10"
    MEDIUM = "11-50"
    LARGE = "51-200"
    XLARGE = "201-500"
    ENTERPRISE = "500+"
    UNKNOWN = "Unknown"


class Product(BaseModel):
    """Product/Tool offered by company"""
    name: str
    description: Optional[str] = None
    url: Optional[HttpUrl] = None
    category: Optional[CompanyCategory] = None
    pricing: Optional[str] = None  # "Free", "Freemium", "$X/month"
    launch_date: Optional[datetime] = None


class Funding(BaseModel):
    """Company funding information"""
    total_raised: Optional[str] = None  # e.g., "11.3B USD"
    total_raised_usd: Optional[float] = None  # Numeric version
    last_round: Optional[FundingRound] = None
    last_round_date: Optional[datetime] = None
    last_round_amount: Optional[str] = None
    investors: List[str] = Field(default_factory=list)
    valuation: Optional[str] = None


class SocialMedia(BaseModel):
    """Social media profiles"""
    twitter: Optional[str] = None
    linkedin: Optional[str] = None
    github: Optional[str] = None
    youtube: Optional[str] = None
    facebook: Optional[str] = None
    instagram: Optional[str] = None


class VisibilityScore(BaseModel):
    """AI Visibility/GEO Score across platforms"""
    overall: int = Field(ge=0, le=100, description="Overall visibility score")
    chatgpt: Optional[int] = Field(None, ge=0, le=100)
    claude: Optional[int] = Field(None, ge=0, le=100)
    perplexity: Optional[int] = Field(None, ge=0, le=100)
    gemini: Optional[int] = Field(None, ge=0, le=100)
    copilot: Optional[int] = Field(None, ge=0, le=100)
    last_calculated: datetime = Field(default_factory=datetime.utcnow)
    
    @field_validator('overall', 'chatgpt', 'claude', 'perplexity', 'gemini', 'copilot')
    @classmethod
    def validate_score(cls, v):
        if v is not None and (v < 0 or v > 100):
            raise ValueError('Score must be between 0 and 100')
        return v


class DataSource(BaseModel):
    """Source of data for this company"""
    name: str  # e.g., "ProductHunt", "Crunchbase"
    url: Optional[HttpUrl] = None
    last_scraped: datetime = Field(default_factory=datetime.utcnow)
    data_points: List[str] = Field(default_factory=list)  # What data came from this source


class Company(BaseModel):
    """Complete company model"""
    # Core identifiers
    id: str = Field(..., description="Unique company ID (e.g., comp_12345)")
    name: str = Field(..., min_length=1, max_length=200)
    slug: Optional[str] = None  # URL-friendly name
    
    # Basic info
    description: Optional[str] = Field(None, max_length=2000)
    tagline: Optional[str] = Field(None, max_length=200)  # Short description
    website: Optional[HttpUrl] = None
    logo_url: Optional[HttpUrl] = None
    
    # Location & Dates
    founded_year: Optional[int] = Field(None, ge=1900, le=2100)
    headquarters: Optional[str] = None
    is_remote: bool = False
    
    # Categorization
    categories: List[CompanyCategory] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)  # Additional tags
    
    # Team
    team_size: Optional[TeamSize] = None
    founders: List[str] = Field(default_factory=list)
    
    # Financial
    funding: Optional[Funding] = None
    is_acquired: bool = False
    acquired_by: Optional[str] = None
    acquired_date: Optional[datetime] = None
    
    # Products
    products: List[Product] = Field(default_factory=list)
    
    # Metrics
    visibility_score: Optional[VisibilityScore] = None
    monthly_visits: Optional[int] = None  # Website traffic
    github_stars: Optional[int] = None
    twitter_followers: Optional[int] = None
    
    # Social
    social_media: Optional[SocialMedia] = None
    
    # Data provenance
    sources: List[DataSource] = Field(default_factory=list)
    first_seen: datetime = Field(default_factory=datetime.utcnow)
    last_updated: datetime = Field(default_factory=datetime.utcnow)
    data_quality_score: int = Field(50, ge=0, le=100)  # How complete is the data
    
    # Additional metadata
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "comp_12345",
                "name": "OpenAI",
                "slug": "openai",
                "description": "AI research and deployment company",
                "tagline": "Creating safe AGI that benefits all of humanity",
                "website": "https://openai.com",
                "founded_year": 2015,
                "headquarters": "San Francisco, CA, USA",
                "categories": ["LLM", "Research Lab", "API Provider"],
                "team_size": "500+",
                "funding": {
                    "total_raised": "11.3B USD",
                    "total_raised_usd": 11300000000,
                    "last_round": "Series C",
                    "last_round_date": "2023-01-15T00:00:00Z",
                    "investors": ["Microsoft", "Sequoia Capital"]
                },
                "products": [
                    {
                        "name": "ChatGPT",
                        "description": "Conversational AI assistant",
                        "url": "https://chat.openai.com",
                        "pricing": "Freemium"
                    }
                ],
                "visibility_score": {
                    "overall": 98,
                    "chatgpt": 100,
                    "claude": 95,
                    "perplexity": 97
                }
            }
        }


class CompanyCreate(BaseModel):
    """Schema for creating a new company"""
    name: str
    description: Optional[str] = None
    website: Optional[HttpUrl] = None
    categories: List[CompanyCategory] = Field(default_factory=list)


class CompanyUpdate(BaseModel):
    """Schema for updating a company"""
    name: Optional[str] = None
    description: Optional[str] = None
    website: Optional[HttpUrl] = None
    categories: Optional[List[CompanyCategory]] = None


class CompanySearchQuery(BaseModel):
    """Schema for search queries"""
    q: Optional[str] = None  # Search term
    categories: Optional[List[CompanyCategory]] = None
    min_funding: Optional[float] = None
    max_funding: Optional[float] = None
    founded_after: Optional[int] = None  # Year
    founded_before: Optional[int] = None  # Year
    team_size: Optional[List[TeamSize]] = None
    has_funding: Optional[bool] = None
    min_visibility_score: Optional[int] = Field(None, ge=0, le=100)
    limit: int = Field(10, ge=1, le=100)
    offset: int = Field(0, ge=0)


class CompanySearchResponse(BaseModel):
    """Response for search queries"""
    total: int
    limit: int
    offset: int
    results: List[Company]


class HealthCheck(BaseModel):
    """API health check response"""
    status: str = "healthy"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    version: str = "1.0.0"
    database_connected: bool = True
    total_companies: int = 0
