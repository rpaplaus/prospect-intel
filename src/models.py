"""
Data models for the Prospect Intel application.
Using Pydantic for validation and serialization.
"""

from pydantic import BaseModel, HttpUrl, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class ConfidenceLevel(str, Enum):
    """Confidence level for AI-generated insights."""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class CompanyProfile(BaseModel):
    """Company information gathered from various sources."""
    
    name: str
    domain: Optional[HttpUrl] = None
    industry: Optional[str] = None
    size: Optional[str] = None  # e.g., "1-10", "11-50", "51-200"
    location: Optional[str] = None
    description: Optional[str] = None
    founded_year: Optional[int] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Acme Corp",
                "domain": "https://acme.com",
                "industry": "SaaS",
                "size": "51-200",
                "location": "São Paulo, Brazil",
                "description": "Cloud-based project management platform",
                "founded_year": 2018
            }
        }


class NewsArticle(BaseModel):
    """News article related to the prospect company."""
    
    title: str
    url: HttpUrl
    published_date: datetime
    source: str
    summary: Optional[str] = None
    relevance_score: Optional[float] = Field(None, ge=0.0, le=1.0)
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Acme Corp Expands to European Market",
                "url": "https://techcrunch.com/...",
                "published_date": "2024-01-28T10:00:00Z",
                "source": "TechCrunch",
                "summary": "Opening offices in London and Berlin...",
                "relevance_score": 0.85
            }
        }


class PainPoint(BaseModel):
    """Identified pain point for the prospect."""
    
    description: str
    confidence: ConfidenceLevel
    reasoning: str
    category: Optional[str] = None  # e.g., "Operations", "Sales", "Technology"
    
    class Config:
        json_schema_extra = {
            "example": {
                "description": "Managing distributed teams across time zones",
                "confidence": "high",
                "reasoning": "Recent EU expansion mentioned in news...",
                "category": "Operations"
            }
        }


class IceBreaker(BaseModel):
    """Suggested ice breaker for sales conversation."""
    
    text: str
    context: str  # Why this ice breaker is relevant
    based_on: str  # What data point this is based on (e.g., "Recent news", "Company growth")
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "I saw you're expanding to Europe. How are you handling coordination?",
                "context": "Shows research, opens discussion about distributed work",
                "based_on": "Recent news about EU expansion"
            }
        }


class ProspectBriefing(BaseModel):
    """Complete briefing for a prospect."""
    
    company: CompanyProfile
    news: List[NewsArticle] = []
    pain_points: List[PainPoint] = []
    ice_breakers: List[IceBreaker] = []
    generated_at: datetime = Field(default_factory=datetime.now)
    sources_used: List[str] = []
    
    class Config:
        json_schema_extra = {
            "example": {
                "company": {"name": "Acme Corp"},
                "news": [],
                "pain_points": [],
                "ice_breakers": [],
                "generated_at": "2024-02-06T14:30:00Z",
                "sources_used": ["NewsAPI", "Web Scraping", "OpenAI"]
            }
        }
