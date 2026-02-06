"""Setup script for Prospect Intel CLI."""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="prospect-intel",
    version="0.1.0",
    author="Rodrigo Paplauskas",
    author_email="your.email@example.com",
    description="AI-powered sales intelligence CLI tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/rpaplaus/prospect-intel",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Sales/Business Development",
        "Topic :: Office/Business :: Sales",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.10",
    install_requires=[
        "typer[all]>=0.12.0",
        "rich>=13.7.0",
        "openai>=1.12.0",
        "requests>=2.31.0",
        "pydantic>=2.6.0",
        "pydantic-settings>=2.1.0",
        "python-dotenv>=1.0.0",
        "beautifulsoup4>=4.12.3",
        "lxml>=5.1.0",
        "feedparser>=6.0.11",
        "jinja2>=3.1.3",
    ],
    extras_require={
        "dev": [
            "pytest>=8.0.0",
            "pytest-cov>=4.1.0",
            "pytest-mock>=3.12.0",
            "black>=24.1.1",
            "flake8>=7.0.0",
            "mypy>=1.8.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "prospect-intel=src.cli:app",
        ],
    },
    include_package_data=True,
    package_data={
        "src": ["generators/templates/*.md"],
    },
)
