"""
Weather Tool
Fetches weather and air quality information for Lahore
Now using WeatherAPI.com (Free tier: 1M calls/month)
"""

import requests
from typing import Dict
from datetime import datetime
from src.utils.logger import app_logger
from src.utils.config import config

class WeatherTool:
    """Fetches weather and AQI data using WeatherAPI.com"""
    
    def __init__(self):
        self.api_key = config.get_env('OPENWEATHER_API_KEY')  # Using same env var for WeatherAPI key
        self.city = config.get_env('CITY', 'Lahore')
        self.country = config.get_env('COUNTRY_CODE', 'PK')
        self.base_url = "http://api.weatherapi.com/v1"
        
    def get_current_weather(self) -> Dict:
        """Get current weather conditions from WeatherAPI.com"""
        try:
            app_logger.info(f"🌤️  Fetching weather for {self.city}...")
            
            url = f"{self.base_url}/current.json"
            
            params = {
                'key': self.api_key,
                'q': self.city,
                'aqi': 'yes'  # Include AQI data
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            current = data['current']
            location = data['location']
            
            weather_info = {
                'temperature': round(current['temp_c'], 1),
                'feels_like': round(current['feelslike_c'], 1),
                'humidity': current['humidity'],
                'description': current['condition']['text'],
                'wind_speed': round(current['wind_kph'], 1),
                'pressure': current['pressure_mb'],
                'visibility': current['vis_km'],
                'sunrise': location.get('sunrise', 'N/A'),  # WeatherAPI doesn't provide this in current
                'sunset': location.get('sunset', 'N/A'),
                'icon': current['condition']['icon']
            }
            
            app_logger.info(f"✅ Weather: {weather_info['temperature']}°C, {weather_info['description']}")
            return weather_info
            
        except requests.exceptions.RequestException as e:
            app_logger.error(f"❌ Error fetching weather: {e}")
            return {}
        except Exception as e:
            app_logger.error(f"❌ Unexpected error in weather tool: {e}")
            return {}
    
    def get_forecast(self, days: int = 3) -> list:
        """Get weather forecast for next few days using WeatherAPI.com"""
        try:
            app_logger.info(f"📅 Fetching {days}-day forecast...")
            
            url = f"{self.base_url}/forecast.json"
            
            params = {
                'key': self.api_key,
                'q': self.city,
                'days': min(days, 3),  # Free tier allows up to 3 days
                'aqi': 'yes'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            daily_forecast = []
            
            for day in data['forecast']['forecastday']:
                daily_forecast.append({
                    'date': datetime.strptime(day['date'], '%Y-%m-%d').strftime('%A, %b %d'),
                    'temp_max': round(day['day']['maxtemp_c'], 1),
                    'temp_min': round(day['day']['mintemp_c'], 1),
                    'condition': day['day']['condition']['text']
                })
            
            app_logger.info(f"✅ Fetched {len(daily_forecast)}-day forecast")
            return daily_forecast[:days]
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching forecast: {e}")
            return []
    
    def get_air_quality(self) -> Dict:
        """Get air quality index (AQI) from WeatherAPI.com"""
        try:
            app_logger.info("🌬️  Fetching air quality data...")
            
            # WeatherAPI includes AQI in current weather, so we'll fetch it
            url = f"{self.base_url}/current.json"
            
            params = {
                'key': self.api_key,
                'q': self.city,
                'aqi': 'yes'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('current', {}).get('air_quality'):
                aqi_data = data['current']['air_quality']
                
                # WeatherAPI uses US EPA index (1-6 scale)
                us_epa_index = aqi_data.get('us-epa-index', 0)
                
                aqi_descriptions = {
                    1: 'Good',
                    2: 'Moderate',
                    3: 'Unhealthy for Sensitive Groups',
                    4: 'Unhealthy',
                    5: 'Very Unhealthy',
                    6: 'Hazardous'
                }
                
                air_quality = {
                    'aqi': us_epa_index,
                    'description': aqi_descriptions.get(us_epa_index, 'Unknown'),
                    'pm2_5': round(aqi_data.get('pm2_5', 0), 2),
                    'pm10': round(aqi_data.get('pm10', 0), 2),
                    'co': round(aqi_data.get('co', 0), 2),
                    'no2': round(aqi_data.get('no2', 0), 2),
                    'o3': round(aqi_data.get('o3', 0), 2)
                }
                
                app_logger.info(f"✅ AQI: {air_quality['description']} ({us_epa_index})")
                return air_quality
            
            return {}
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching air quality: {e}")
            return {}
    
    def get_complete_weather_report(self) -> Dict:
        """Get air quality index (AQI) from WeatherAPI.com"""
        try:
            app_logger.info("🌬️  Fetching air quality data...")
            
            # WeatherAPI includes AQI in current weather, so we'll fetch it
            url = f"{self.base_url}/current.json"
            
            params = {
                'key': self.api_key,
                'q': self.city,
                'aqi': 'yes'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('current', {}).get('air_quality'):
                aqi_data = data['current']['air_quality']
                
                # WeatherAPI uses US EPA index (1-6 scale)
                us_epa_index = aqi_data.get('us-epa-index', 0)
                
                aqi_descriptions = {
                    1: 'Good',
                    2: 'Moderate',
                    3: 'Unhealthy for Sensitive Groups',
                    4: 'Unhealthy',
                    5: 'Very Unhealthy',
                    6: 'Hazardous'
                }
                
                air_quality = {
                    'aqi': us_epa_index,
                    'description': aqi_descriptions.get(us_epa_index, 'Unknown'),
                    'pm2_5': round(aqi_data.get('pm2_5', 0), 2),
                    'pm10': round(aqi_data.get('pm10', 0), 2),
                    'co': round(aqi_data.get('co', 0), 2),
                    'no2': round(aqi_data.get('no2', 0), 2),
                    'o3': round(aqi_data.get('o3', 0), 2)
                }
                
                app_logger.info(f"✅ AQI: {air_quality['description']} ({us_epa_index})")
                return air_quality
            
            return {}
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching air quality: {e}")
            return {}
    
    def get_complete_weather_report(self) -> Dict:
        """Get complete weather report including current, forecast, and AQI"""
        return {
            'current': self.get_current_weather(),
            'forecast': self.get_forecast(),
            'air_quality': self.get_air_quality()
        }
