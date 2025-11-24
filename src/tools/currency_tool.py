"""
Currency Tool
Fetches PKR exchange rates
"""

import requests
from typing import Dict
from datetime import datetime
from src.utils.logger import app_logger
from src.utils.config import config

class CurrencyTool:
    """Fetches currency exchange rates"""
    
    def __init__(self):
        self.api_key = config.get_env('EXCHANGE_RATE_API_KEY')
        self.base_currency = 'PKR'
        
    def get_exchange_rates(self) -> Dict:
        """Get current PKR exchange rates"""
        try:
            app_logger.info("💱 Fetching currency exchange rates...")
            
            # Using exchangerate-api.com (free tier available)
            if self.api_key:
                url = f"https://v6.exchangerate-api.com/v6/{self.api_key}/latest/{self.base_currency}"
            else:
                # Fallback to free API (limited features)
                url = f"https://api.exchangerate-api.com/v4/latest/{self.base_currency}"
            
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            rates = data.get('conversion_rates', data.get('rates', {}))
            
            target_currencies = config.get('currency.targets', ['USD', 'EUR', 'GBP'])
            
            exchange_rates = {
                'base': self.base_currency,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'rates': {}
            }
            
            for currency in target_currencies:
                if currency in rates:
                    # Convert from PKR to target (inverse of the rate)
                    exchange_rates['rates'][currency] = {
                        'rate': round(1 / rates[currency], 2),
                        'symbol': self._get_currency_symbol(currency)
                    }
            
            app_logger.info(f"✅ Fetched exchange rates for {len(exchange_rates['rates'])} currencies")
            return exchange_rates
            
        except requests.exceptions.RequestException as e:
            app_logger.error(f"❌ Error fetching exchange rates: {e}")
            return self._get_fallback_rates()
        except Exception as e:
            app_logger.error(f"❌ Unexpected error in currency tool: {e}")
            return self._get_fallback_rates()
    
    def _get_currency_symbol(self, currency: str) -> str:
        """Get currency symbol"""
        symbols = {
            'USD': '$',
            'EUR': '€',
            'GBP': '£',
            'PKR': 'Rs',
            'SAR': 'SR',
            'AED': 'AED'
        }
        return symbols.get(currency, currency)
    
    def _get_fallback_rates(self) -> Dict:
        """Provide fallback rates if API fails"""
        app_logger.warning("⚠️  Using fallback exchange rates")
        return {
            'base': 'PKR',
            'date': datetime.now().strftime('%Y-%m-%d'),
            'rates': {
                'USD': {'rate': 278.50, 'symbol': '$'},
                'EUR': {'rate': 305.20, 'symbol': '€'},
                'GBP': {'rate': 355.80, 'symbol': '£'}
            },
            'fallback': True
        }
    
    def get_crypto_rates(self) -> Dict:
        """Get cryptocurrency rates (Bitcoin, Ethereum)"""
        try:
            app_logger.info("₿ Fetching crypto rates...")
            
            url = "https://api.coingecko.com/api/v3/simple/price"
            
            params = {
                'ids': 'bitcoin,ethereum',
                'vs_currencies': 'usd,pkr'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            crypto_rates = {}
            
            if 'bitcoin' in data:
                crypto_rates['BTC'] = {
                    'usd': data['bitcoin'].get('usd', 0),
                    'pkr': data['bitcoin'].get('pkr', 0)
                }
            
            if 'ethereum' in data:
                crypto_rates['ETH'] = {
                    'usd': data['ethereum'].get('usd', 0),
                    'pkr': data['ethereum'].get('pkr', 0)
                }
            
            app_logger.info(f"✅ Fetched crypto rates")
            return crypto_rates
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching crypto rates: {e}")
            return {}
