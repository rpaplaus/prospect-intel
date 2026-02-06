"""
Example unit tests for Prospect Intel.
Run with: pytest
"""

import pytest
from src.models import CompanyProfile, NewsArticle, PainPoint, ConfidenceLevel
from datetime import datetime


class TestModels:
    """Test Pydantic models."""
    
    def test_company_profile_creation(self):
        """Test basic CompanyProfile creation."""
        company = CompanyProfile(
            name="Test Corp",
            industry="SaaS",
            size="51-200"
        )
        
        assert company.name == "Test Corp"
        assert company.industry == "SaaS"
        assert company.size == "51-200"
    
    def test_news_article_creation(self):
        """Test NewsArticle model."""
        article = NewsArticle(
            title="Test Article",
            url="https://example.com/article",
            published_date=datetime.now(),
            source="Test Source"
        )
        
        assert article.title == "Test Article"
        assert article.source == "Test Source"
    
    def test_pain_point_creation(self):
        """Test PainPoint model."""
        pain_point = PainPoint(
            description="High customer churn",
            confidence=ConfidenceLevel.HIGH,
            reasoning="Based on recent news"
        )
        
        assert pain_point.description == "High customer churn"
        assert pain_point.confidence == ConfidenceLevel.HIGH


# Add more tests as you develop
# Example areas to test:
# - Collectors (with mocked API responses)
# - Analyzers (with mocked LLM responses)
# - Generators (template rendering)
