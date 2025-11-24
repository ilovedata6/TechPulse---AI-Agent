# TechPulse Agent 🤖

**Your Daily Tech Intelligence Assistant for AI Engineers**

TechPulse Agent is an intelligent automation system designed specifically for AI/ML engineers in Pakistan. It aggregates crucial daily information and delivers a comprehensive briefing directly to your inbox every morning.

## 🎯 Features

### 1. **Tech Intelligence**
- Latest AI/ML news and breakthroughs
- Trending GitHub repositories
- New research papers from ArXiv
- Industry updates and insights

### 2. **Local Context**
- Lahore weather forecast and Air Quality Index (AQI)
- Prayer times for the day
- PKR to USD/EUR exchange rates

### 3. **Career Intelligence**
- Latest AI/ML job postings in Pakistan
- Remote opportunities for international markets
- Freelancing trends and rates

### 4. **Learning & Development**
- New AI/ML courses and tutorials
- Trending tools and frameworks
- Community highlights from Reddit/HN

### 5. **Automated Delivery**
- Daily email summary at your preferred time
- Clean, formatted HTML reports
- Mobile-friendly design

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/TechPulse-Agent.git
cd TechPulse-Agent
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
copy .env.example .env
# Edit .env with your API keys and credentials
```

5. Update configuration:
```bash
# Edit config/settings.yaml with your preferences
```

## ⚙️ Configuration

### Required API Keys
- **OpenAI API Key** (or other LLM provider)
- **NewsAPI Key** (free tier available)
- **OpenWeatherMap API Key** (free tier available)
- **Gmail App Password** (for email sending)

### Optional API Keys
- **GitHub Personal Access Token** (for higher rate limits)
- **ExchangeRate-API Key** (free tier available)

## 📋 Usage

### One-time Manual Run
```bash
python src/main.py --mode manual
```

### Schedule Daily Runs
```bash
python src/main.py --mode scheduled --time "07:00"
```

### Test Individual Tools
```bash
python src/main.py --test weather
python src/main.py --test news
```

## 🏗️ Project Structure

```
TechPulse-Agent/
├── src/
│   ├── agents/          # Agent orchestration logic
│   ├── tools/           # Individual tool implementations
│   ├── utils/           # Utility functions
│   └── main.py          # Entry point
├── config/              # Configuration files
├── logs/                # Application logs
├── templates/           # Email HTML templates
├── .env                 # Environment variables (not in git)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🔧 Customization

Edit `config/settings.yaml` to customize:
- Email delivery time
- News sources and topics
- Location preferences
- Report sections to include/exclude

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - feel free to use this for personal or commercial projects.

## 🙏 Acknowledgments

Built with ❤️ for the AI engineering community in Pakistan.

---

**Made by AI Engineers, for AI Engineers** 🚀
