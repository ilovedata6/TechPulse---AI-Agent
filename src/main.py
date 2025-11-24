"""
TechPulse Agent - Main Entry Point
Daily Tech Intelligence Assistant for AI Engineers
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.agents.tech_pulse_agent import TechPulseAgent
from src.utils.logger import app_logger
from src.utils.config import config

def run_agent(send_email: bool = True):
    """Run the agent once"""
    try:
        agent = TechPulseAgent()
        success = agent.run(send_email=send_email)
        return success
    except Exception as e:
        app_logger.error(f"❌ Fatal error: {e}")
        return False

def test_tools():
    """Test all agent tools"""
    try:
        app_logger.info("🧪 Running tool diagnostics...")
        agent = TechPulseAgent()
        results = agent.test_tools()
        
        print("\n" + "=" * 60)
        print("🧪 TOOL TEST RESULTS")
        print("=" * 60)
        
        for tool, status in results.items():
            status_emoji = "✅" if status else "❌"
            print(f"{status_emoji} {tool.replace('_', ' ').title()}: {'PASS' if status else 'FAIL'}")
        
        print("=" * 60 + "\n")
        
        passed = sum(results.values())
        total = len(results)
        print(f"Results: {passed}/{total} tools passed")
        
        return passed == total
        
    except Exception as e:
        app_logger.error(f"❌ Error running tests: {e}")
        return False

def schedule_agent():
    """Schedule the agent to run daily"""
    try:
        run_time = config.get('schedule.run_time', '07:00')
        hour, minute = run_time.split(':')
        
        app_logger.info(f"⏰ Scheduling TechPulse Agent to run daily at {run_time}")
        
        scheduler = BlockingScheduler()
        
        # Schedule daily run
        trigger = CronTrigger(hour=int(hour), minute=int(minute))
        scheduler.add_job(
            func=run_agent,
            trigger=trigger,
            id='techpulse_daily_run',
            name='TechPulse Daily Intelligence Briefing',
            replace_existing=True
        )
        
        app_logger.info("✅ Scheduler started. Press Ctrl+C to exit.")
        print(f"\n🤖 TechPulse Agent is now scheduled to run daily at {run_time}")
        print("Press Ctrl+C to stop\n")
        
        scheduler.start()
        
    except KeyboardInterrupt:
        app_logger.info("⏹️  Scheduler stopped by user")
    except Exception as e:
        app_logger.error(f"❌ Error in scheduler: {e}")

def validate_config():
    """Validate configuration before running"""
    app_logger.info("🔍 Validating configuration...")
    
    if not config.validate():
        print("\n❌ Configuration validation failed!")
        print("\n📋 Setup Instructions:")
        print("1. Copy .env.example to .env")
        print("2. Fill in all required API keys:")
        print("   - OPENAI_API_KEY")
        print("   - NEWS_API_KEY (https://newsapi.org/)")
        print("   - OPENWEATHER_API_KEY (https://openweathermap.org/)")
        print("   - GMAIL_USER and GMAIL_APP_PASSWORD")
        print("   - RECIPIENT_EMAIL")
        print("\n3. Update config/settings.yaml with your preferences")
        print("\n💡 Check README.md for detailed setup instructions\n")
        return False
    
    app_logger.info("✅ Configuration validated successfully")
    return True

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='TechPulse Agent - Your Daily Tech Intelligence Assistant',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run agent once and send email
  python src/main.py --mode manual
  
  # Run agent without sending email
  python src/main.py --mode manual --no-email
  
  # Schedule daily runs at 7 AM
  python src/main.py --mode scheduled
  
  # Test all tools
  python src/main.py --mode test
  
  # Validate configuration
  python src/main.py --mode validate
        """
    )
    
    parser.add_argument(
        '--mode',
        choices=['manual', 'scheduled', 'test', 'validate'],
        default='manual',
        help='Operation mode'
    )
    
    parser.add_argument(
        '--no-email',
        action='store_true',
        help='Skip sending email (for testing)'
    )
    
    args = parser.parse_args()
    
    # Print banner
    print("\n" + "=" * 60)
    print("🤖 TechPulse Agent - Daily Tech Intelligence Assistant")
    print("   Made with ❤️ for AI Engineers in Pakistan")
    print("=" * 60 + "\n")
    
    # Handle different modes
    if args.mode == 'validate':
        validate_config()
        
    elif args.mode == 'test':
        if validate_config():
            test_tools()
    
    elif args.mode == 'manual':
        if validate_config():
            send_email = not args.no_email
            success = run_agent(send_email=send_email)
            sys.exit(0 if success else 1)
    
    elif args.mode == 'scheduled':
        if validate_config():
            schedule_agent()
    
    print("\n")

if __name__ == "__main__":
    main()
