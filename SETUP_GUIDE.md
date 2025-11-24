# TechPulse Agent - Setup Guide

Welcome to TechPulse Agent! This guide will help you set up your daily tech intelligence assistant.

## 🎯 What This Agent Does

TechPulse Agent automatically gathers and delivers a comprehensive daily briefing including:
- 🗞️ Latest AI/ML news and research papers
- 🌤️ Lahore weather forecast and Air Quality Index
- 💱 PKR exchange rates (USD, EUR, GBP)
- 💼 Latest AI/ML job opportunities
- 📚 New learning resources and tools
- 📧 Formatted HTML email delivered to your inbox

## 📋 Prerequisites

1. **Python 3.8 or higher**
2. **Gmail account** with App Password enabled
3. **API Keys** (all have free tiers):
   - OpenAI API Key (optional, for future LLM features)
   - NewsAPI Key
   - OpenWeatherMap API Key
   - ExchangeRate-API Key (optional)

## 🚀 Quick Start

### Step 1: Clone and Setup

```bash
cd d:\PSCA\AI_Agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Get API Keys

#### 📰 NewsAPI (Required)
1. Go to https://newsapi.org/
2. Sign up for a free account
3. Copy your API key

#### 🌤️ OpenWeatherMap (Required)
1. Go to https://openweathermap.org/api
2. Sign up for a free account
3. Go to API Keys section
4. Copy your API key

#### 💱 ExchangeRate-API (Optional)
1. Go to https://www.exchangerate-api.com/
2. Sign up for a free account (1,500 requests/month)
3. Copy your API key

#### 🤖 OpenAI (Optional - for future features)
1. Go to https://platform.openai.com/
2. Sign up and add payment method
3. Create an API key

### Step 3: Setup Gmail App Password

1. Go to your Google Account settings
2. Enable 2-Factor Authentication if not already enabled
3. Go to Security → 2-Step Verification → App passwords
4. Generate a new app password for "Mail"
5. Copy the 16-character password

### Step 4: Configure Environment

```bash
# Copy the example file
copy .env.example .env

# Edit .env with your favorite text editor
notepad .env
```

Fill in your credentials:
```env
OPENAI_API_KEY=sk-your-key-here
GMAIL_USER=your.email@gmail.com
GMAIL_APP_PASSWORD=your-16-char-app-password
RECIPIENT_EMAIL=your.email@gmail.com
NEWS_API_KEY=your-newsapi-key
OPENWEATHER_API_KEY=your-openweather-key
EXCHANGE_RATE_API_KEY=your-exchangerate-key
```

### Step 5: Customize Settings

Edit `config/settings.yaml` to customize:
- Email delivery time
- News sources and topics
- Report sections to include
- Location preferences

## ✅ Validate Setup

```bash
python src/main.py --mode validate
```

This will check if all required configurations are present.

## 🧪 Test Tools

```bash
python src/main.py --mode test
```

This will test each tool individually to ensure everything works.

## 🏃 Run the Agent

### One-time Run (with email)
```bash
python src/main.py --mode manual
```

### One-time Run (without email, for testing)
```bash
python src/main.py --mode manual --no-email
```

### Schedule Daily Runs
```bash
python src/main.py --mode scheduled
```

This will run the agent daily at the time specified in `config/settings.yaml` (default: 7:00 AM).

## 📧 What the Email Looks Like

You'll receive a beautifully formatted HTML email with:
- Header with date and branding
- Weather section with colorful gradient
- Tech news articles with descriptions
- GitHub trending repositories
- Currency exchange rates in highlighted boxes
- Job opportunities with apply links
- Learning resources and recommendations
- Professional footer

## 🔧 Customization

### Change Email Time
Edit `config/settings.yaml`:
```yaml
schedule:
  run_time: "08:00"  # Change to your preferred time
```

### Add/Remove Sections
Edit `config/settings.yaml`:
```yaml
report:
  sections:
    - tech_news
    - weather
    - currency
    - jobs
    - learning
```

### Filter News Topics
Edit `config/settings.yaml`:
```yaml
tech_news:
  topics:
    - "your custom topic"
    - "another topic"
```

## 🐛 Troubleshooting

### Email Not Sending
- ✅ Check Gmail App Password is correct (16 characters, no spaces)
- ✅ Ensure 2FA is enabled on your Google account
- ✅ Check GMAIL_USER and RECIPIENT_EMAIL are valid

### API Errors
- ✅ Verify API keys are correct
- ✅ Check you haven't exceeded free tier limits
- ✅ Ensure API keys are active (not expired)

### Import Errors
```bash
pip install -r requirements.txt --upgrade
```

## 📊 Logs

Check logs for detailed information:
```
logs/techpulse.log
```

## 🔄 Schedule with Windows Task Scheduler

For production use, schedule with Windows Task Scheduler:

1. Open Task Scheduler
2. Create Basic Task
3. Name: "TechPulse Daily Briefing"
4. Trigger: Daily at 7:00 AM
5. Action: Start a program
   - Program: `d:\PSCA\AI_Agent\venv\Scripts\python.exe`
   - Arguments: `src/main.py --mode manual`
   - Start in: `d:\PSCA\AI_Agent`

## 💡 Tips

1. **Test First**: Always run with `--no-email` flag first to verify data
2. **Check Logs**: Monitor `logs/techpulse.log` for issues
3. **API Limits**: Free tier APIs have rate limits - the agent is optimized for daily use
4. **Customize**: Edit `config/settings.yaml` to match your interests
5. **Backup**: Keep your `.env` file secure and backed up

## 🎉 You're All Set!

Your TechPulse Agent is ready to deliver daily intelligence briefings directly to your inbox every morning!

## 🆘 Need Help?

- Check the logs: `logs/techpulse.log`
- Run tests: `python src/main.py --mode test`
- Validate config: `python src/main.py --mode validate`

---

**Made with ❤️ in Lahore, Pakistan** 🇵🇰
