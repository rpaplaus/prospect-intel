# 🎯 Prospect Intel CLI

> Know your prospect before the call

A command-line tool that generates comprehensive sales briefings for B2B prospects using AI and public data sources.

## 🚀 Features

- **Company Intelligence**: Automatically gathers company data, size, industry, and overview
- **Recent News**: Finds and summarizes relevant news from the last 30 days
- **Pain Point Analysis**: Uses AI to identify likely challenges the prospect is facing
- **Personalized Ice Breakers**: Generates conversation starters based on recent events
- **Professional Briefings**: Exports clean, readable Markdown reports

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/prospect-intel.git
cd prospect-intel

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
# Edit .env and add your API keys
```

## 🔑 API Keys Required

1. **OpenAI API** - For AI analysis ([Get key](https://platform.openai.com/api-keys))
2. **NewsAPI** - For news articles ([Get key](https://newsapi.org/register)) - Free tier available
3. **Clearbit** (optional) - For company data ([Get key](https://clearbit.com/)) - Can fallback to web scraping

## 🎮 Usage

### Basic Research
```bash
prospect-intel research "Acme Corp"
```

### With Industry Context
```bash
prospect-intel research "Acme Corp" --industry "SaaS"
```

### Specify Output Location
```bash
prospect-intel research "Acme Corp" --output custom-briefing.md
```

### View Saved Briefings
```bash
prospect-intel list
```

## 📁 Project Structure

```
prospect-intel/
├── src/
│   ├── cli.py              # Main CLI interface
│   ├── config.py           # Configuration management
│   ├── collectors/         # Data collection modules
│   ├── analyzers/          # AI analysis modules
│   ├── generators/         # Briefing generation
│   └── utils/              # Helper functions
├── data/
│   ├── industries.json     # Industry pain points database
│   └── briefings/          # Generated briefings
├── tests/                  # Unit tests
└── requirements.txt        # Python dependencies
```

## 🔧 Development

```bash
# Run tests
pytest

# Run with debug logging
prospect-intel research "Acme Corp" --debug

# Development mode installation
pip install -e .
```

## 📊 Example Output

See [example-briefing.md](examples/acme-corp-briefing.md) for a sample briefing.

## 🛣️ Roadmap

- [x] MVP - Basic research and briefing generation
- [ ] Cache system to avoid redundant API calls
- [ ] PDF export
- [ ] Batch processing for multiple companies
- [ ] CRM integration (Salesforce, HubSpot)

## 📝 License

MIT

## 👤 Author

Rodrigo Paplauskas
- Portfolio: [www.paplauskas.com.br]
- GitHub: [@rpaplaus](https://github.com/rpaplaus)
- LinkedIn: [https://www.linkedin.com/in/rodrigo-paplauskas-68075534/]

## 🙏 Acknowledgments

Created to practice programming in Python using APIs. LLMs
