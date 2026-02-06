"""
News collector using NewsAPI.
Fetches recent news articles related to the prospect company.
"""

import requests
from typing import List
from datetime import datetime, timedelta

from src.models import NewsArticle
from src.config import settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class NewsCollector:
    """Collects news articles from NewsAPI."""
    
    def __init__(self):
        self.api_key = settings.news_api_key
        self.base_url = settings.news_api_base_url
        self.session = requests.Session()
        
    def collect(self, company_name: str, days_back: int = 30, max_results: int = 5) -> List[NewsArticle]:
        """
        Collect recent news articles about the company.
        
        Args:
            company_name: Name of the company
            days_back: How many days back to search
            max_results: Maximum number of articles to return
            
        Returns:
            List of NewsArticle objects
        """
        logger.info(f"Collecting news for: {company_name} (last {days_back} days)")
        
        # Calculate date range
        to_date = datetime.now()
        from_date = to_date - timedelta(days=days_back)
        
        # Build query
        url = f"{self.base_url}/everything"
        params = {
            "q": f'"{company_name}"',  # Exact phrase search
            "from": from_date.strftime("%Y-%m-%d"),
            "to": to_date.strftime("%Y-%m-%d"),
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": max_results,
            "apiKey": self.api_key
        }
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data.get("status") != "ok":
                logger.error(f"NewsAPI error: {data.get('message')}")
                return []
            
            articles = []
            for item in data.get("articles", []):
                try:
                    article = NewsArticle(
                        title=item["title"],
                        url=item["url"],
                        published_date=datetime.fromisoformat(item["publishedAt"].replace("Z", "+00:00")),
                        source=item["source"]["name"],
                        summary=item.get("description")
                    )
                    articles.append(article)
                except Exception as e:
                    logger.warning(f"Failed to parse article: {e}")
                    continue
            
            logger.info(f"Found {len(articles)} news articles")
            return articles
            
        except requests.RequestException as e:
            logger.error(f"Failed to fetch news: {e}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error collecting news: {e}")
            return []
