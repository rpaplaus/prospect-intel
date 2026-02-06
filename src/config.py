"""
Configuration management using Pydantic Settings.
Loads environment variables and provides type-safe config access.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # OpenAI Configuration
    openai_api_key: str
    openai_model: str = "gpt-4-turbo-preview"
    
    # News API Configuration
    news_api_key: str
    news_api_base_url: str = "https://newsapi.org/v2"
    
    # Clearbit API (optional)
    clearbit_api_key: Optional[str] = None
    
    # Application Settings
    log_level: str = "INFO"
    output_dir: str = "data/briefings"
    cache_enabled: bool = True
    cache_ttl_hours: int = 24
    
    # Rate Limiting
    news_api_rate_limit: int = 10
    openai_rate_limit: int = 20
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )


# Global settings instance
settings = Settings()
