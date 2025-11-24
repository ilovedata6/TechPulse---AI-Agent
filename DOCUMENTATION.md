# TechPulse Agent - Project Documentation

## 📖 Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Features](#features)
4. [Technology Stack](#technology-stack)
5. [Project Structure](#project-structure)
6. [Setup & Installation](#setup--installation)
7. [Usage](#usage)
8. [Customization](#customization)
9. [API Documentation](#api-documentation)
10. [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

**TechPulse Agent** is an intelligent automation system designed for AI/ML engineers in Pakistan. It acts as your personal tech intelligence assistant, gathering and curating relevant information from multiple sources and delivering a comprehensive daily briefing to your email.

### Why This Project?

As an AI Engineer in Lahore, you need to stay updated with:
- Latest AI/ML developments and research
- Local weather conditions (including AQI - important in Lahore)
- Currency exchange rates for international work
- Job opportunities and market trends
- New learning resources and tools

Instead of manually checking multiple websites every morning, TechPulse Agent does it all for you in one automated daily report.

---

## 🏗️ Architecture

### High-Level Design

```
┌─────────────────────────────────────────────────────┐
│              TechPulse Agent (Orchestrator)         │
└────────────────────┬────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
    ┌────▼────┐            ┌────▼────┐
    │  Tools  │            │ Config  │
    └────┬────┘            └────┬────┘
         │                      │
    ┌────┴─────────────────────┴────┐
    │                                │
┌───▼───┐  ┌───────┐  ┌──────┐  ┌──▼───┐
│ News  │  │Weather│  │Currency│ │Email │
└───────┘  └───────┘  └──────┘  └──────┘
    │          │          │          │
┌───▼──────────▼──────────▼──────────▼───┐
│         External APIs & Services         │
│ (NewsAPI, OpenWeather, ExchangeRate...)  │
└──────────────────────────────────────────┘
```

### Component Breakdown

1. **Main Agent** (`tech_pulse_agent.py`)
   - Orchestrates all tools
   - Coordinates data gathering
   - Generates reports
   - Handles errors gracefully

2. **Tools** (Individual modules)
   - `news_fetcher.py` - Fetches tech news, GitHub trends, ArXiv papers
   - `weather_tool.py` - Gets weather, forecast, and AQI
   - `currency_tool.py` - Retrieves exchange rates
   - `job_scraper.py` - Searches job opportunities
   - `learning_tool.py` - Discovers learning resources
   - `email_sender.py` - Sends formatted HTML emails

3. **Utilities**
   - `config.py` - Configuration management
   - `logger.py` - Structured logging

4. **Configuration**
   - `settings.yaml` - User preferences
   - `.env` - Sensitive credentials

---

## ✨ Features

### Current Features

#### 1. Tech Intelligence
- ✅ Latest AI/ML news from top sources
- ✅ Trending GitHub repositories
- ✅ Latest research papers from ArXiv
- ✅ Intelligent filtering by relevance

#### 2. Local Context
- ✅ Real-time Lahore weather
- ✅ 3-day weather forecast
- ✅ Air Quality Index (AQI)
- ✅ Sunrise/sunset times

#### 3. Financial Intelligence
- ✅ PKR to USD/EUR/GBP exchange rates
- ✅ Cryptocurrency rates (BTC, ETH)
- ✅ Historical trend indicators

#### 4. Career Intelligence
- ✅ Latest remote AI/ML job postings
- ✅ Freelance rate information
- ✅ Local market insights for Pakistan
- ✅ In-demand skills tracking

#### 5. Learning & Development
- ✅ Curated learning resources
- ✅ New courses and tutorials
- ✅ Tool recommendations
- ✅ YouTube channel suggestions

#### 6. Email Delivery
- ✅ Beautiful HTML email formatting
- ✅ Mobile-responsive design
- ✅ Customizable sections
- ✅ Reliable SMTP delivery

### Future Enhancements

- [ ] LLM-powered summarization
- [ ] Sentiment analysis of news
- [ ] Custom alert system
- [ ] Web dashboard
- [ ] Mobile app notifications
- [ ] Integration with Slack/Discord
- [ ] PDF report generation
- [ ] Analytics and insights
- [ ] Multi-language support
- [ ] Voice briefing (audio)

---

## 🛠️ Technology Stack

### Core
- **Python 3.8+** - Primary language
- **APScheduler** - Task scheduling
- **Requests** - HTTP client
- **BeautifulSoup4** - HTML parsing

### Configuration & Data
- **python-dotenv** - Environment management
- **PyYAML** - YAML configuration
- **Jinja2** - Email templating

### Logging & Monitoring
- **Loguru** - Structured logging
- **Rich** - Console formatting

### APIs Used
- **NewsAPI** - Tech news
- **OpenWeatherMap** - Weather & AQI
- **GitHub API** - Trending repos
- **ArXiv API** - Research papers
- **Remotive API** - Job listings
- **ExchangeRate-API** - Currency rates
- **CoinGecko API** - Crypto rates

---

## 📁 Project Structure

```
TechPulse-Agent/
│
├── src/                          # Source code
│   ├── agents/
│   │   └── tech_pulse_agent.py  # Main orchestrator
│   │
│   ├── tools/                   # Individual tools
│   │   ├── news_fetcher.py
│   │   ├── weather_tool.py
│   │   ├── currency_tool.py
│   │   ├── job_scraper.py
│   │   ├── learning_tool.py
│   │   └── email_sender.py
│   │
│   ├── utils/                   # Utilities
│   │   ├── config.py
│   │   └── logger.py
│   │
│   └── main.py                  # Entry point
│
├── config/                      # Configuration
│   └── settings.yaml
│
├── logs/                        # Log files
│   └── techpulse.log
│
├── .env                         # Environment variables (not in git)
├── .env.example                 # Template for .env
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Python dependencies
├── README.md                    # Project overview
├── SETUP_GUIDE.md              # Setup instructions
├── DOCUMENTATION.md            # This file
├── setup.bat                   # Windows setup script
└── run.bat                     # Quick run script
```

---

## 🚀 Setup & Installation

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions.

Quick setup:
```bash
# Run setup script
setup.bat

# Configure environment
notepad .env

# Validate setup
python src\main.py --mode validate

# Test tools
python src\main.py --mode test

# Run agent
python src\main.py --mode manual
```

---

## 💻 Usage

### Command Line Interface

```bash
# Run once with email
python src\main.py --mode manual

# Run once without email (testing)
python src\main.py --mode manual --no-email

# Schedule daily runs
python src\main.py --mode scheduled

# Test all tools
python src\main.py --mode test

# Validate configuration
python src\main.py --mode validate
```

### Quick Run Scripts

```bash
# Windows
run.bat
```

### Programmatic Usage

```python
from src.agents.tech_pulse_agent import TechPulseAgent

# Create agent
agent = TechPulseAgent()

# Run complete workflow
agent.run(send_email=True)

# Gather intelligence only
data = agent.gather_intelligence()

# Test tools
results = agent.test_tools()
```

---

## ⚙️ Customization

### Email Schedule

Edit `config/settings.yaml`:
```yaml
schedule:
  run_time: "07:00"  # 24-hour format
  run_days: ["monday", "tuesday", "wednesday", "thursday", "friday"]
```

### Report Sections

```yaml
report:
  sections:
    - tech_news      # Include tech news
    - weather        # Include weather
    - currency       # Include currency rates
    - jobs           # Include job listings
    - learning       # Include learning resources
```

### News Topics

```yaml
tech_news:
  topics:
    - "artificial intelligence"
    - "machine learning"
    - "your custom topic"
```

### Location

Update `.env`:
```env
CITY=Karachi
LATITUDE=24.8607
LONGITUDE=67.0011
```

---

## 📚 API Documentation

### News Fetcher

```python
from src.tools.news_fetcher import NewsFetcher

fetcher = NewsFetcher()

# Get AI/ML news
news = fetcher.fetch_ai_news()

# Get GitHub trending
repos = fetcher.fetch_github_trending()

# Get ArXiv papers
papers = fetcher.fetch_arxiv_papers()

# Get all at once
all_news = fetcher.get_all_news()
```

### Weather Tool

```python
from src.tools.weather_tool import WeatherTool

weather = WeatherTool()

# Get current weather
current = weather.get_current_weather()

# Get forecast
forecast = weather.get_forecast(days=3)

# Get air quality
aqi = weather.get_air_quality()

# Get complete report
report = weather.get_complete_weather_report()
```

### Currency Tool

```python
from src.tools.currency_tool import CurrencyTool

currency = CurrencyTool()

# Get exchange rates
rates = currency.get_exchange_rates()

# Get crypto rates
crypto = currency.get_crypto_rates()
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. Import Errors
**Problem**: Module not found errors
**Solution**:
```bash
pip install -r requirements.txt --upgrade
```

#### 2. Email Not Sending
**Problem**: SMTP authentication failed
**Solutions**:
- Enable 2FA on Google Account
- Generate App Password (not regular password)
- Check GMAIL_APP_PASSWORD has no spaces
- Verify GMAIL_USER is correct

#### 3. API Rate Limits
**Problem**: API returns 429 error
**Solution**:
- Free tiers have daily limits
- Wait 24 hours or upgrade to paid tier
- Check API dashboard for usage

#### 4. Weather API Error
**Problem**: Weather data not fetching
**Solutions**:
- Verify OPENWEATHER_API_KEY
- Check city name spelling
- Ensure latitude/longitude are correct

#### 5. News API Empty Results
**Problem**: No news articles returned
**Solutions**:
- Check NEWS_API_KEY is valid
- Verify you haven't exceeded 100 requests/day (free tier)
- Try different search terms

### Debug Mode

Enable detailed logging:
```yaml
# config/settings.yaml
logging:
  level: "DEBUG"
```

Check logs:
```bash
type logs\techpulse.log
```

### Test Individual Components

```python
from src.agents.tech_pulse_agent import TechPulseAgent

agent = TechPulseAgent()

# Test specific tool
weather = agent.weather_tool.get_current_weather()
print(weather)
```

---

## 📊 Performance

### API Call Optimization
- Batched requests where possible
- Caching for repeated data
- Parallel API calls using async
- Graceful fallbacks

### Resource Usage
- Memory: ~50-100 MB during execution
- CPU: Minimal (I/O bound)
- Network: ~10-20 API calls per run
- Storage: ~1 MB logs per month

---

## 🔒 Security

### Best Practices
- ✅ API keys in `.env` (not in code)
- ✅ `.env` in `.gitignore`
- ✅ Gmail App Password (not main password)
- ✅ No sensitive data in logs
- ✅ HTTPS for all API calls

### Recommendations
- Use environment-specific `.env` files
- Rotate API keys periodically
- Monitor API usage dashboards
- Keep dependencies updated

---

## 📈 Monitoring

### Logs Location
```
logs/techpulse.log
```

### Log Levels
- **DEBUG**: Detailed information
- **INFO**: General information
- **WARNING**: Warning messages
- **ERROR**: Error messages

### What to Monitor
- Email delivery success rate
- API response times
- Failed API calls
- Error patterns

---

## 🤝 Contributing

### How to Contribute
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write/update tests
5. Submit a pull request

### Code Style
- Follow PEP 8
- Use type hints
- Add docstrings
- Keep functions small and focused

---

## 📝 License

MIT License - Feel free to use and modify for personal or commercial use.

---

## 🙏 Acknowledgments

- **APIs**: Thanks to all free API providers
- **Community**: AI/ML community in Pakistan
- **Inspiration**: Daily tech newsletter services

---

## 📞 Support

- **Issues**: Check logs first
- **Questions**: See SETUP_GUIDE.md
- **Bugs**: Create detailed bug reports

---

**Made with ❤️ for AI Engineers in Pakistan** 🇵🇰

Last Updated: November 24, 2025
