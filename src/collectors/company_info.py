"""
Company information collector.
Fetches company data from Clearbit API or web scraping as fallback.
"""

import requests
from typing import Optional
from bs4 import BeautifulSoup

from src.models import CompanyProfile
from src.config import settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class CompanyInfoCollector:
    """Collects company information from various sources."""
    
    def __init__(self):
        self.clearbit_api_key = settings.clearbit_api_key
        self.session = requests.Session()
        
    def collect(self, company_name: str, industry: Optional[str] = None) -> CompanyProfile:
        """
        Collect company information.
        
        Args:
            company_name: Name of the company
            industry: Optional industry hint
            
        Returns:
            CompanyProfile with collected data
        """
        logger.info(f"Collecting company info for: {company_name}")
        
        # Try Clearbit first if API key is available
        if self.clearbit_api_key:
            try:
                profile = self._fetch_from_clearbit(company_name)
                if profile:
                    logger.info("Successfully fetched from Clearbit")
                    return profile
            except Exception as e:
                logger.warning(f"Clearbit fetch failed: {e}")
        
        # Fallback to basic web scraping
        logger.info("Using web scraping fallback")
        return self._fetch_from_web(company_name, industry)
    
    def _fetch_from_clearbit(self, company_name: str) -> Optional[CompanyProfile]:
        """
        Fetch company data from Clearbit API.
        
        Args:
            company_name: Company name to search
            
        Returns:
            CompanyProfile or None if not found
        """
        url = "https://company.clearbit.com/v1/domains/find"
        params = {"name": company_name}
        headers = {"Authorization": f"Bearer {self.clearbit_api_key}"}
        
        response = self.session.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        return CompanyProfile(
            name=data.get("name", company_name),
            domain=data.get("domain"),
            industry=data.get("category", {}).get("industry"),
            size=self._format_company_size(data.get("metrics", {}).get("employees")),
            location=data.get("geo", {}).get("city"),
            description=data.get("description"),
            founded_year=data.get("foundedYear")
        )
    
    def _fetch_from_web(self, company_name: str, industry: Optional[str] = None) -> CompanyProfile:
        """
        Fallback method using basic web scraping.
        
        Args:
            company_name: Company name
            industry: Optional industry hint
            
        Returns:
            Basic CompanyProfile
        """
        # TODO: Implement basic web scraping
        # For MVP, return minimal profile
        logger.warning("Web scraping not fully implemented - returning basic profile")
        
        return CompanyProfile(
            name=company_name,
            industry=industry,
            description=f"Company profile for {company_name}"
        )
    
    @staticmethod
    def _format_company_size(employees: Optional[int]) -> Optional[str]:
        """
        Format employee count into size ranges.
        
        Args:
            employees: Number of employees
            
        Returns:
            Size range string (e.g., "51-200")
        """
        if employees is None:
            return None
        
        if employees <= 10:
            return "1-10"
        elif employees <= 50:
            return "11-50"
        elif employees <= 200:
            return "51-200"
        elif employees <= 500:
            return "201-500"
        elif employees <= 1000:
            return "501-1000"
        else:
            return "1000+"
