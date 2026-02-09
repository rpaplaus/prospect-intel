"""
Main CLI interface for Prospect Intel.
Uses Typer for command-line argument parsing and Rich for beautiful output.
"""

import typer
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from pathlib import Path
from typing import Optional
from datetime import datetime

from src.config import settings
from src.collectors.company_info import CompanyInfoCollector
from src.collectors.news_search import NewsCollector
from src.analyzers.llm_analyzer import LLMAnalyzer
from src.generators.briefing import BriefingGenerator
from src.utils.logger import setup_logger

# Initialize
app = typer.Typer(
    name="prospect-intel",
    help="🎯 Generate comprehensive sales briefings for B2B prospects",
    add_completion=False
)
console = Console()
logger = setup_logger(__name__)


@app.command()
def research(
    company_name: str = typer.Argument(..., help="Name of the company to research"),
    industry: str = typer.Option("", "--industry", "-i", help="Industry sector (e.g., SaaS, E-commerce)"),
    output: str = typer.Option("", "--output", "-o", help="Output file path (default: auto-generated)"),
    debug: bool = typer.Option(False, "--debug", help="Enable debug logging")
):
    """
    Research a prospect company and generate a sales briefing.
    
    Example:
        prospect-intel research "Acme Corp" --industry SaaS
        prospect-intel research Shopify --industry "E-commerce"
    """
    
    if debug:
        logger.setLevel("DEBUG")
    
    console.print(f"\n[bold blue]🎯 Researching: {company_name}[/bold blue]\n")
    
    # Convert empty string to None
    industry_value = industry if industry else None
    output_path = Path(output) if output else None
    
    try:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            
            # Step 1: Collect company data
            task1 = progress.add_task("🏢 Gathering company information...", total=None)
            company_collector = CompanyInfoCollector()
            company_profile = company_collector.collect(company_name, industry_value)
            progress.update(task1, completed=True)
            console.print(f"✓ Company data collected: {company_profile.name}")
            
            # Step 2: Collect news
            task2 = progress.add_task("📰 Searching recent news...", total=None)
            news_collector = NewsCollector()
            news_articles = news_collector.collect(company_name)
            progress.update(task2, completed=True)
            console.print(f"✓ Found {len(news_articles)} news articles")
            
            # Step 3: AI Analysis
            task3 = progress.add_task("🤖 Analyzing with AI...", total=None)
            analyzer = LLMAnalyzer()
            pain_points = analyzer.identify_pain_points(company_profile, news_articles, industry_value)
            ice_breakers = analyzer.generate_ice_breakers(company_profile, news_articles)
            progress.update(task3, completed=True)
            console.print(f"✓ Identified {len(pain_points)} pain points")
            console.print(f"✓ Generated {len(ice_breakers)} ice breakers")
            
            # Step 4: Generate briefing
            task4 = progress.add_task("📝 Generating briefing...", total=None)
            generator = BriefingGenerator()
            
            # Determine output path
            if output_path is None:
                timestamp = datetime.now().strftime("%Y-%m-%d")
                safe_name = company_name.lower().replace(" ", "-").replace(".", "")
                output_path = Path(settings.output_dir) / f"{safe_name}-{timestamp}.md"
            
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            briefing = generator.generate(
                company_profile,
                news_articles,
                pain_points,
                ice_breakers,
                output_path=output_path
            )
            progress.update(task4, completed=True)
        
        # Success message
        console.print(f"\n[bold green]✅ Research complete![/bold green]")
        console.print(f"📄 Briefing saved: [cyan]{output_path}[/cyan]\n")
        
        # Preview
        console.print("[bold]Preview:[/bold]")
        console.print(f"  Company: {company_profile.name}")
        console.print(f"  News articles: {len(news_articles)}")
        console.print(f"  Pain points: {len(pain_points)}")
        console.print(f"  Ice breakers: {len(ice_breakers)}\n")
        
    except Exception as e:
        logger.error(f"Error during research: {e}", exc_info=True)
        console.print(f"\n[bold red]❌ Error: {e}[/bold red]\n")
        raise typer.Exit(code=1)


@app.command()
def list_briefings():
    """
    List all generated briefings.
    """
    briefings_dir = Path(settings.output_dir)
    
    if not briefings_dir.exists():
        console.print("[yellow]No briefings found yet.[/yellow]")
        return
    
    briefings = sorted(briefings_dir.glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    
    if not briefings:
        console.print("[yellow]No briefings found yet.[/yellow]")
        return
    
    console.print(f"\n[bold]📋 Generated Briefings ({len(briefings)}):[/bold]\n")
    
    for briefing in briefings:
        modified = datetime.fromtimestamp(briefing.stat().st_mtime)
        console.print(f"  • {briefing.name} [dim]({modified.strftime('%Y-%m-%d %H:%M')})[/dim]")
    
    console.print()


@app.command()
def config_check():
    """
    Check if configuration is properly set up.
    """
    console.print("\n[bold]🔧 Configuration Check:[/bold]\n")
    
    checks = [
        ("OpenAI API Key", bool(settings.openai_api_key and settings.openai_api_key != "sk-your-key-here")),
        ("News API Key", bool(settings.news_api_key and settings.news_api_key != "your-newsapi-key-here")),
        ("Output Directory", Path(settings.output_dir).exists() or "Will be created"),
    ]
    
    for name, status in checks:
        if status is True:
            console.print(f"  ✓ {name}: [green]Configured[/green]")
        elif status is False:
            console.print(f"  ✗ {name}: [red]Missing[/red]")
        else:
            console.print(f"  ~ {name}: [yellow]{status}[/yellow]")
    
    console.print()


@app.callback()
def main():
    """
    Prospect Intel CLI - Know your prospect before the call.
    """
    pass


if __name__ == "__main__":
    app()
