"""
Configuration Management Module
Loads and manages configuration from YAML and environment variables
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration manager for TechPulse Agent"""
    
    def __init__(self):
        self.config_path = Path(__file__).parent.parent.parent / "config" / "settings.yaml"
        self.config = self._load_config()
        self.env = self._load_env()
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            print(f"⚠️  Configuration file not found: {self.config_path}")
            return {}
        except Exception as e:
            print(f"❌ Error loading configuration: {e}")
            return {}
    
    def _load_env(self) -> Dict[str, str]:
        """Load environment variables"""
        return {
            # OpenAI
            'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY', ''),
            
            # Email
            'GMAIL_USER': os.getenv('GMAIL_USER', ''),
            'GMAIL_APP_PASSWORD': os.getenv('GMAIL_APP_PASSWORD', ''),
            'RECIPIENT_EMAIL': os.getenv('RECIPIENT_EMAIL', ''),
            
            # APIs
            'NEWS_API_KEY': os.getenv('NEWS_API_KEY', ''),
            'OPENWEATHER_API_KEY': os.getenv('OPENWEATHER_API_KEY', ''),
            'EXCHANGE_RATE_API_KEY': os.getenv('EXCHANGE_RATE_API_KEY', ''),
            'GITHUB_TOKEN': os.getenv('GITHUB_TOKEN', ''),
            
            # Location
            'CITY': os.getenv('CITY', 'Lahore'),
            'COUNTRY_CODE': os.getenv('COUNTRY_CODE', 'PK'),
            'LATITUDE': os.getenv('LATITUDE', '31.5204'),
            'LONGITUDE': os.getenv('LONGITUDE', '74.3587'),
            'TIMEZONE': os.getenv('TIMEZONE', 'Asia/Karachi'),
        }
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
                
        return value if value is not None else default
    
    def get_env(self, key: str, default: str = '') -> str:
        """Get environment variable"""
        return self.env.get(key, default)
    
    def validate(self) -> bool:
        """Validate that all required configurations are present"""
        required_env_vars = [
            'OPENAI_API_KEY',
            'GMAIL_USER',
            'GMAIL_APP_PASSWORD',
            'RECIPIENT_EMAIL',
            'NEWS_API_KEY',
            'OPENWEATHER_API_KEY'
        ]
        
        missing = []
        for var in required_env_vars:
            if not self.get_env(var):
                missing.append(var)
        
        if missing:
            print(f"❌ Missing required environment variables: {', '.join(missing)}")
            print("💡 Please check your .env file")
            return False
        
        return True

# Global config instance
config = Config()
