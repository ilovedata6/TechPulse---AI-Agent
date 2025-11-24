"""
TechPulse Agent
Main orchestrator that coordinates all tools and generates the daily report
"""

from typing import Dict
from datetime import datetime
from src.utils.logger import app_logger
from src.utils.config import config
from src.tools.news_fetcher import NewsFetcher
from src.tools.weather_tool import WeatherTool
from src.tools.currency_tool import CurrencyTool
from src.tools.job_scraper import JobScraper
from src.tools.learning_tool import LearningTool
from src.tools.email_sender import EmailSender

class TechPulseAgent:
    """
    Main AI Agent that orchestrates all tools to generate
    a comprehensive daily intelligence briefing
    """
    
    def __init__(self):
        app_logger.info("🤖 Initializing TechPulse Agent...")
        
        # Initialize all tools
        self.news_fetcher = NewsFetcher()
        self.weather_tool = WeatherTool()
        self.currency_tool = CurrencyTool()
        self.job_scraper = JobScraper()
        self.learning_tool = LearningTool()
        self.email_sender = EmailSender()
        
        app_logger.info("✅ TechPulse Agent initialized successfully")
    
    def gather_intelligence(self) -> Dict:
        """
        Gather intelligence from all sources
        """
        app_logger.info("🔍 Starting intelligence gathering...")
        
        intelligence = {}
        
        # Gather weather data
        try:
            app_logger.info("=" * 50)
            app_logger.info("WEATHER & AIR QUALITY")
            app_logger.info("=" * 50)
            intelligence['weather'] = self.weather_tool.get_complete_weather_report()
        except Exception as e:
            app_logger.error(f"Error gathering weather: {e}")
            intelligence['weather'] = {}
        
        # Gather news and research
        try:
            app_logger.info("=" * 50)
            app_logger.info("TECH NEWS & RESEARCH")
            app_logger.info("=" * 50)
            intelligence['news'] = self.news_fetcher.get_all_news()
        except Exception as e:
            app_logger.error(f"Error gathering news: {e}")
            intelligence['news'] = {}
        
        # Gather currency rates
        try:
            app_logger.info("=" * 50)
            app_logger.info("CURRENCY EXCHANGE")
            app_logger.info("=" * 50)
            intelligence['currency'] = self.currency_tool.get_exchange_rates()
        except Exception as e:
            app_logger.error(f"Error gathering currency: {e}")
            intelligence['currency'] = {}
        
        # Gather job opportunities
        try:
            app_logger.info("=" * 50)
            app_logger.info("JOB OPPORTUNITIES")
            app_logger.info("=" * 50)
            intelligence['jobs'] = self.job_scraper.search_jobs()
            intelligence['freelance_rates'] = self.job_scraper.get_freelance_rates()
            intelligence['market_insights'] = self.job_scraper.get_local_market_insights()
        except Exception as e:
            app_logger.error(f"Error gathering jobs: {e}")
            intelligence['jobs'] = []
        
        # Gather learning resources
        try:
            app_logger.info("=" * 50)
            app_logger.info("LEARNING RESOURCES")
            app_logger.info("=" * 50)
            intelligence['learning'] = self.learning_tool.get_learning_resources()
            intelligence['tools'] = self.learning_tool.get_tool_recommendations()
        except Exception as e:
            app_logger.error(f"Error gathering learning resources: {e}")
            intelligence['learning'] = []
        
        app_logger.info("=" * 50)
        app_logger.info("✅ Intelligence gathering complete!")
        app_logger.info("=" * 50)
        
        return intelligence
    
    def generate_summary(self, intelligence: Dict) -> str:
        """
        Generate a text summary of the intelligence
        """
        summary_parts = []
        
        summary_parts.append("=" * 60)
        summary_parts.append("🤖 TECHPULSE DAILY INTELLIGENCE BRIEFING")
        summary_parts.append(f"📅 {datetime.now().strftime('%A, %B %d, %Y')}")
        summary_parts.append("=" * 60)
        summary_parts.append("")
        
        # Weather summary
        if intelligence.get('weather', {}).get('current'):
            weather = intelligence['weather']['current']
            summary_parts.append("🌤️  WEATHER (Lahore)")
            summary_parts.append(f"   Temperature: {weather.get('temperature')}°C ({weather.get('description')})")
            summary_parts.append(f"   Feels Like: {weather.get('feels_like')}°C")
            summary_parts.append(f"   Humidity: {weather.get('humidity')}%")
            
            if intelligence['weather'].get('air_quality'):
                aqi = intelligence['weather']['air_quality']
                summary_parts.append(f"   Air Quality: {aqi.get('description')} (AQI: {aqi.get('aqi')})")
            summary_parts.append("")
        
        # News summary
        if intelligence.get('news', {}).get('tech_news'):
            summary_parts.append("🗞️  TOP AI/ML NEWS")
            for i, article in enumerate(intelligence['news']['tech_news'][:3], 1):
                summary_parts.append(f"   {i}. {article['title']}")
                summary_parts.append(f"      Source: {article['source']}")
            summary_parts.append("")
        
        # Currency summary
        if intelligence.get('currency', {}).get('rates'):
            summary_parts.append("💱 EXCHANGE RATES (PKR)")
            for curr, data in intelligence['currency']['rates'].items():
                summary_parts.append(f"   1 {curr} = {data['symbol']} {data['rate']}")
            summary_parts.append("")
        
        # Jobs summary
        if intelligence.get('jobs'):
            summary_parts.append("💼 JOB OPPORTUNITIES")
            for i, job in enumerate(intelligence['jobs'][:3], 1):
                summary_parts.append(f"   {i}. {job['title']} - {job['company']}")
                summary_parts.append(f"      Location: {job['location']}")
            summary_parts.append("")
        
        # Learning resources
        if intelligence.get('learning'):
            summary_parts.append("📚 LEARNING RESOURCES")
            for i, resource in enumerate(intelligence['learning'][:3], 1):
                summary_parts.append(f"   {i}. {resource['title']}")
            summary_parts.append("")
        
        summary_parts.append("=" * 60)
        summary_parts.append("Generated by TechPulse Agent | Made with ❤️ in Lahore")
        summary_parts.append("=" * 60)
        
        return "\n".join(summary_parts)
    
    def run(self, send_email: bool = True) -> bool:
        """
        Run the complete agent workflow
        """
        try:
            app_logger.info("🚀 Starting TechPulse Agent run...")
            app_logger.info(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Gather all intelligence
            intelligence = self.gather_intelligence()
            
            # Generate and display summary
            summary = self.generate_summary(intelligence)
            print("\n" + summary + "\n")
            
            # Send email report
            if send_email:
                app_logger.info("📧 Sending email report...")
                success = self.email_sender.send_report(intelligence)
                
                if success:
                    app_logger.info("✅ TechPulse Agent run completed successfully!")
                    return True
                else:
                    app_logger.warning("⚠️  TechPulse Agent completed but email failed")
                    return False
            else:
                app_logger.info("✅ TechPulse Agent run completed (email skipped)")
                return True
                
        except Exception as e:
            app_logger.error(f"❌ Error during agent run: {e}")
            return False
    
    def test_tools(self) -> Dict:
        """
        Test all tools individually
        """
        app_logger.info("🧪 Testing all tools...")
        
        results = {
            'news_fetcher': False,
            'weather_tool': False,
            'currency_tool': False,
            'job_scraper': False,
            'learning_tool': False,
            'email_sender': False
        }
        
        # Test news fetcher
        try:
            news = self.news_fetcher.fetch_ai_news()
            results['news_fetcher'] = len(news) > 0
            app_logger.info(f"✅ News Fetcher: {'PASS' if results['news_fetcher'] else 'FAIL'}")
        except Exception as e:
            app_logger.error(f"❌ News Fetcher: FAIL - {e}")
        
        # Test weather tool
        try:
            weather = self.weather_tool.get_current_weather()
            results['weather_tool'] = bool(weather)
            app_logger.info(f"✅ Weather Tool: {'PASS' if results['weather_tool'] else 'FAIL'}")
        except Exception as e:
            app_logger.error(f"❌ Weather Tool: FAIL - {e}")
        
        # Test currency tool
        try:
            currency = self.currency_tool.get_exchange_rates()
            results['currency_tool'] = bool(currency)
            app_logger.info(f"✅ Currency Tool: {'PASS' if results['currency_tool'] else 'FAIL'}")
        except Exception as e:
            app_logger.error(f"❌ Currency Tool: FAIL - {e}")
        
        # Test job scraper
        try:
            jobs = self.job_scraper.search_jobs()
            results['job_scraper'] = True  # Will work even with empty results
            app_logger.info(f"✅ Job Scraper: PASS")
        except Exception as e:
            app_logger.error(f"❌ Job Scraper: FAIL - {e}")
        
        # Test learning tool
        try:
            learning = self.learning_tool.get_learning_resources()
            results['learning_tool'] = len(learning) > 0
            app_logger.info(f"✅ Learning Tool: {'PASS' if results['learning_tool'] else 'FAIL'}")
        except Exception as e:
            app_logger.error(f"❌ Learning Tool: FAIL - {e}")
        
        # Test email sender
        try:
            results['email_sender'] = self.email_sender.send_test_email()
            app_logger.info(f"✅ Email Sender: {'PASS' if results['email_sender'] else 'FAIL'}")
        except Exception as e:
            app_logger.error(f"❌ Email Sender: FAIL - {e}")
        
        return results
