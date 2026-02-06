"""
LLM-based analyzer for extracting insights.
Uses OpenAI GPT-4 to identify pain points and generate ice breakers.
"""

import json
from typing import List, Optional
from openai import OpenAI

from src.models import CompanyProfile, NewsArticle, PainPoint, IceBreaker, ConfidenceLevel
from src.config import settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class LLMAnalyzer:
    """Analyzes data using LLM to extract insights."""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = settings.openai_model
        
    def identify_pain_points(
        self,
        company: CompanyProfile,
        news: List[NewsArticle],
        industry: Optional[str] = None
    ) -> List[PainPoint]:
        """
        Identify likely pain points for the prospect.
        
        Args:
            company: Company profile
            news: Recent news articles
            industry: Optional industry context
            
        Returns:
            List of identified pain points
        """
        logger.info("Identifying pain points with LLM")
        
        # Build context
        news_summary = self._format_news_for_prompt(news[:3])  # Top 3 most recent
        
        prompt = f"""You are a B2B sales intelligence analyst. Based on the following information about a company, identify 3 likely pain points they may be experiencing.

COMPANY INFO:
- Name: {company.name}
- Industry: {industry or company.industry or "Unknown"}
- Size: {company.size or "Unknown"}
- Description: {company.description or "No description available"}

RECENT NEWS:
{news_summary}

For each pain point, provide:
1. Clear description (1-2 sentences)
2. Confidence level (high/medium/low)
3. Brief reasoning based on the data
4. Category (e.g., Operations, Sales, Technology, Finance)

Respond ONLY with valid JSON in this exact format:
[
  {{
    "description": "...",
    "confidence": "high",
    "reasoning": "...",
    "category": "..."
  }}
]"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a B2B sales intelligence analyst. Respond only with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content.strip()
            
            # Parse JSON response
            pain_points_data = json.loads(content)
            
            pain_points = []
            for item in pain_points_data[:3]:  # Limit to 3
                pain_points.append(PainPoint(
                    description=item["description"],
                    confidence=ConfidenceLevel(item["confidence"].lower()),
                    reasoning=item["reasoning"],
                    category=item.get("category")
                ))
            
            logger.info(f"Identified {len(pain_points)} pain points")
            return pain_points
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse LLM response as JSON: {e}")
            return []
        except Exception as e:
            logger.error(f"Error identifying pain points: {e}")
            return []
    
    def generate_ice_breakers(
        self,
        company: CompanyProfile,
        news: List[NewsArticle]
    ) -> List[IceBreaker]:
        """
        Generate personalized ice breakers for sales conversations.
        
        Args:
            company: Company profile
            news: Recent news articles
            
        Returns:
            List of ice breaker suggestions
        """
        logger.info("Generating ice breakers with LLM")
        
        news_summary = self._format_news_for_prompt(news[:3])
        
        prompt = f"""You are helping a sales professional prepare for a call. Generate 2 personalized ice breakers based on recent company news and context.

COMPANY: {company.name}

RECENT NEWS:
{news_summary}

Requirements for ice breakers:
- Natural and conversational (not overly salesy)
- Based on specific, recent events or data
- Shows genuine interest and research
- Easy to transition to business discussion
- Keep each ice breaker to 1-2 sentences

Respond ONLY with valid JSON in this exact format:
[
  {{
    "text": "I saw that...",
    "context": "This works because...",
    "based_on": "Recent news about..."
  }}
]"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a sales enablement expert. Respond only with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=600
            )
            
            content = response.choices[0].message.content.strip()
            ice_breakers_data = json.loads(content)
            
            ice_breakers = []
            for item in ice_breakers_data[:2]:  # Limit to 2
                ice_breakers.append(IceBreaker(
                    text=item["text"],
                    context=item["context"],
                    based_on=item["based_on"]
                ))
            
            logger.info(f"Generated {len(ice_breakers)} ice breakers")
            return ice_breakers
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse LLM response as JSON: {e}")
            return []
        except Exception as e:
            logger.error(f"Error generating ice breakers: {e}")
            return []
    
    @staticmethod
    def _format_news_for_prompt(news: List[NewsArticle]) -> str:
        """Format news articles for inclusion in prompts."""
        if not news:
            return "No recent news available."
        
        formatted = []
        for i, article in enumerate(news, 1):
            formatted.append(
                f"{i}. {article.title}\n"
                f"   Source: {article.source} | {article.published_date.strftime('%Y-%m-%d')}\n"
                f"   {article.summary or 'No summary available'}"
            )
        
        return "\n\n".join(formatted)
