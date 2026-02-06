"""
Briefing generator using Jinja2 templates.
Creates professional Markdown briefings from collected data.
"""

from pathlib import Path
from typing import List
from datetime import datetime
from jinja2 import Environment, FileSystemLoader

from src.models import CompanyProfile, NewsArticle, PainPoint, IceBreaker, ProspectBriefing
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class BriefingGenerator:
    """Generates formatted briefings from prospect data."""
    
    def __init__(self, template_name: str = "default.md"):
        # Set up Jinja2 environment
        template_dir = Path(__file__).parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(str(template_dir)),
            trim_blocks=True,
            lstrip_blocks=True
        )
        self.template = self.env.get_template(template_name)
        
    def generate(
        self,
        company: CompanyProfile,
        news: List[NewsArticle],
        pain_points: List[PainPoint],
        ice_breakers: List[IceBreaker],
        output_path: Path
    ) -> ProspectBriefing:
        """
        Generate a briefing and save to file.
        
        Args:
            company: Company profile
            news: News articles
            pain_points: Identified pain points
            ice_breakers: Generated ice breakers
            output_path: Where to save the briefing
            
        Returns:
            ProspectBriefing object
        """
        logger.info(f"Generating briefing for {company.name}")
        
        # Create briefing object
        briefing = ProspectBriefing(
            company=company,
            news=news,
            pain_points=pain_points,
            ice_breakers=ice_breakers,
            generated_at=datetime.now(),
            sources_used=self._determine_sources(company, news)
        )
        
        # Render template
        content = self.template.render(
            company=company,
            news=news,
            pain_points=pain_points,
            ice_breakers=ice_breakers,
            generated_at=briefing.generated_at.strftime("%Y-%m-%d %H:%M UTC"),
            sources=", ".join(briefing.sources_used)
        )
        
        # Save to file
        output_path.write_text(content, encoding="utf-8")
        logger.info(f"Briefing saved to {output_path}")
        
        return briefing
    
    @staticmethod
    def _determine_sources(company: CompanyProfile, news: List[NewsArticle]) -> List[str]:
        """Determine which sources were used to gather data."""
        sources = []
        
        # Check if we have detailed company info (likely from API)
        if company.domain or company.founded_year:
            sources.append("Clearbit API")
        else:
            sources.append("Web Research")
        
        # News sources
        if news:
            sources.append("NewsAPI")
        
        # Always use LLM for analysis
        sources.append("OpenAI GPT-4")
        
        return sources
