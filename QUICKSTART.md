# 🚀 Quick Start Guide - Prospect Intel

## Installation Steps

### 1. Clone and Setup
```bash
cd prospect-intel

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### 2. Configure API Keys

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API keys
# You need:
# - OpenAI API key (required)
# - NewsAPI key (required - free at newsapi.org)
# - Clearbit key (optional)
```

Example `.env` file:
```
OPENAI_API_KEY=sk-proj-abc123...
NEWS_API_KEY=1234567890abcdef...
```

### 3. Verify Configuration

```bash
prospect-intel config-check
```

You should see:
```
🔧 Configuration Check:

  ✓ OpenAI API Key: Configured
  ✓ News API Key: Configured
  ~ Output Directory: Will be created
```

## First Research

### Basic Usage
```bash
prospect-intel research "Shopify"
```

### With Industry Context
```bash
prospect-intel research "Nubank" --industry "Fintech"
```

### Custom Output Location
```bash
prospect-intel research "Magazine Luiza" --output custom-briefing.md
```

## Expected Output

The tool will:
1. ✅ Gather company information
2. ✅ Search recent news (last 30 days)
3. ✅ Analyze with AI to identify pain points
4. ✅ Generate personalized ice breakers
5. ✅ Save a formatted Markdown briefing

Example output:
```
🎯 Researching: Shopify

🏢 Gathering company information...
✓ Company data collected: Shopify

📰 Searching recent news...
✓ Found 5 news articles

🤖 Analyzing with AI...
✓ Identified 3 pain points
✓ Generated 2 ice breakers

📝 Generating briefing...

✅ Research complete!
📄 Briefing saved: data/briefings/shopify-2024-02-06.md

Preview:
  Company: Shopify
  News articles: 5
  Pain points: 3
  Ice breakers: 2
```

## View Generated Briefings

```bash
# List all briefings
prospect-intel list

# Open a briefing
cat data/briefings/shopify-2024-02-06.md
# Or use your favorite markdown viewer
```

## Development & Testing

### Run Tests
```bash
pytest
```

### Code Formatting
```bash
black src/
```

### Type Checking
```bash
mypy src/
```

## Common Issues

### "Module not found" errors
```bash
# Make sure you installed in development mode
pip install -e .
```

### "API key not found" errors
```bash
# Check your .env file exists and has correct keys
cat .env
prospect-intel config-check
```

### "No news found"
This is normal for smaller/local companies. The tool will still work and generate insights based on available data.

## Next Steps

1. ✅ Test with different companies
2. ✅ Review generated briefings
3. ✅ Customize for your use case
4. ✅ Add to your portfolio/GitHub

## Need Help?

- Check the main README.md
- Review the strategy document
- Look at example tests in tests/

Happy researching! 🎯
