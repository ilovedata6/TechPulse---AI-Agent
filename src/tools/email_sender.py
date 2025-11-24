"""
Email Sender Tool
Sends formatted email reports via Gmail
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import Dict
from jinja2 import Template
from src.utils.logger import app_logger
from src.utils.config import config

class EmailSender:
    """Sends email reports via Gmail SMTP"""
    
    def __init__(self):
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = config.get_env('GMAIL_USER')
        self.sender_password = config.get_env('GMAIL_APP_PASSWORD')
        self.recipient_email = config.get_env('RECIPIENT_EMAIL')
        
    def send_report(self, report_data: Dict) -> bool:
        """Send the daily intelligence report"""
        try:
            app_logger.info("📧 Preparing to send email report...")
            
            # Create message
            message = MIMEMultipart('alternative')
            message['Subject'] = f"🤖 TechPulse Daily Briefing - {datetime.now().strftime('%B %d, %Y')}"
            message['From'] = self.sender_email
            message['To'] = self.recipient_email
            
            # Create HTML content
            html_content = self._create_html_report(report_data)
            
            # Attach HTML content
            html_part = MIMEText(html_content, 'html')
            message.attach(html_part)
            
            # Send email with improved error handling
            server = None
            try:
                server = smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=30)
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)
                app_logger.info(f"✅ Email sent successfully to {self.recipient_email}")
                return True
            finally:
                if server:
                    try:
                        server.quit()
                    except:
                        pass
            
        except smtplib.SMTPAuthenticationError as e:
            app_logger.error(f"❌ Email authentication failed: {e}")
            app_logger.error("💡 Make sure you're using a Gmail App Password, not your regular password")
            return False
        except smtplib.SMTPException as e:
            app_logger.error(f"❌ SMTP error: {e}")
            return False
        except Exception as e:
            app_logger.error(f"❌ Error sending email: {e}")
            return False
    
    def _create_html_report(self, data: Dict) -> str:
        """Create HTML formatted email report"""
        
        template = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <style>
                body {
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f5f5f5;
                }
                .container {
                    background-color: white;
                    border-radius: 10px;
                    padding: 30px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                }
                .header {
                    text-align: center;
                    border-bottom: 3px solid #4CAF50;
                    padding-bottom: 20px;
                    margin-bottom: 30px;
                }
                .header h1 {
                    color: #2c3e50;
                    margin: 0;
                    font-size: 28px;
                }
                .date {
                    color: #7f8c8d;
                    font-size: 14px;
                    margin-top: 5px;
                }
                .section {
                    margin-bottom: 30px;
                }
                .section-title {
                    color: #2c3e50;
                    font-size: 20px;
                    border-left: 4px solid #4CAF50;
                    padding-left: 15px;
                    margin-bottom: 15px;
                }
                .item {
                    background-color: #f8f9fa;
                    padding: 15px;
                    margin-bottom: 15px;
                    border-radius: 5px;
                    border-left: 3px solid #3498db;
                }
                .item-title {
                    color: #2c3e50;
                    font-weight: bold;
                    margin-bottom: 5px;
                }
                .item-description {
                    color: #555;
                    font-size: 14px;
                }
                .item-meta {
                    color: #7f8c8d;
                    font-size: 12px;
                    margin-top: 8px;
                }
                .weather-box {
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    color: white;
                    padding: 20px;
                    border-radius: 10px;
                    margin-bottom: 15px;
                }
                .weather-temp {
                    font-size: 36px;
                    font-weight: bold;
                }
                .currency-box {
                    background-color: #fff3cd;
                    padding: 15px;
                    border-radius: 5px;
                    border-left: 4px solid #ffc107;
                }
                .footer {
                    text-align: center;
                    margin-top: 30px;
                    padding-top: 20px;
                    border-top: 2px solid #ecf0f1;
                    color: #7f8c8d;
                    font-size: 12px;
                }
                a {
                    color: #3498db;
                    text-decoration: none;
                }
                a:hover {
                    text-decoration: underline;
                }
                .emoji {
                    font-size: 20px;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🤖 TechPulse Daily Briefing</h1>
                    <div class="date">{{ date }}</div>
                </div>
                
                <!-- Weather Section -->
                {% if weather %}
                <div class="section">
                    <h2 class="section-title">🌤️ Weather & Air Quality - Lahore</h2>
                    <div class="weather-box">
                        <div class="weather-temp">{{ weather.current.temperature }}°C</div>
                        <div>{{ weather.current.description }}</div>
                        <div style="margin-top: 10px; font-size: 14px;">
                            Feels like: {{ weather.current.feels_like }}°C | 
                            Humidity: {{ weather.current.humidity }}% | 
                            Wind: {{ weather.current.wind_speed }} km/h
                        </div>
                        {% if weather.air_quality %}
                        <div style="margin-top: 10px; padding-top: 10px; border-top: 1px solid rgba(255,255,255,0.3);">
                            AQI: {{ weather.air_quality.description }} ({{ weather.air_quality.aqi }}) | 
                            PM2.5: {{ weather.air_quality.pm2_5 }}
                        </div>
                        {% endif %}
                    </div>
                </div>
                {% endif %}
                
                <!-- Tech News Section -->
                {% if news.tech_news %}
                <div class="section">
                    <h2 class="section-title">🗞️ Latest AI/ML News</h2>
                    {% for article in news.tech_news[:3] %}
                    <div class="item">
                        <div class="item-title">{{ article.title }}</div>
                        <div class="item-description">{{ article.description }}</div>
                        <div class="item-meta">
                            <a href="{{ article.url }}" target="_blank">Read more</a> | 
                            Source: {{ article.source }}
                        </div>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
                
                <!-- GitHub Trending -->
                {% if news.github_trending %}
                <div class="section">
                    <h2 class="section-title">🐙 GitHub Trending</h2>
                    {% for repo in news.github_trending[:3] %}
                    <div class="item">
                        <div class="item-title">{{ repo.name }}</div>
                        <div class="item-description">{{ repo.description }}</div>
                        <div class="item-meta">
                            ⭐ {{ repo.stars }} | {{ repo.language }} | 
                            <a href="{{ repo.url }}" target="_blank">View Repository</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
                
                <!-- Currency Rates -->
                {% if currency %}
                <div class="section">
                    <h2 class="section-title">💱 Currency Exchange Rates (PKR)</h2>
                    <div class="currency-box">
                        {% for curr, data in currency.rates.items() %}
                        <div style="margin-bottom: 8px;">
                            <strong>1 {{ curr }}</strong> = {{ data.symbol }} {{ data.rate }} PKR
                        </div>
                        {% endfor %}
                    </div>
                </div>
                {% endif %}
                
                <!-- Job Opportunities -->
                {% if jobs %}
                <div class="section">
                    <h2 class="section-title">💼 Latest AI/ML Job Opportunities</h2>
                    {% for job in jobs[:3] %}
                    <div class="item">
                        <div class="item-title">{{ job.title }}</div>
                        <div class="item-description">{{ job.company }} - {{ job.location }}</div>
                        <div class="item-meta">
                            <a href="{{ job.url }}" target="_blank">Apply Now</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
                
                <!-- Learning Resources -->
                {% if learning %}
                <div class="section">
                    <h2 class="section-title">📚 Learning & Development</h2>
                    {% for resource in learning[:3] %}
                    <div class="item">
                        <div class="item-title">{{ resource.title }}</div>
                        <div class="item-description">{{ resource.get('description', resource.get('focus', '')) }}</div>
                        <div class="item-meta">
                            <a href="{{ resource.url }}" target="_blank">Check it out</a>
                        </div>
                    </div>
                    {% endfor %}
                </div>
                {% endif %}
                
                <div class="footer">
                    <p>Generated by TechPulse Agent | Made with ❤️ in Lahore, Pakistan</p>
                    <p>© 2025 TechPulse Agent | AI-Powered Daily Intelligence</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        # Render template
        template_obj = Template(template)
        html = template_obj.render(
            date=datetime.now().strftime('%A, %B %d, %Y'),
            weather=data.get('weather'),
            news=data.get('news', {}),
            currency=data.get('currency'),
            jobs=data.get('jobs', []),
            learning=data.get('learning', [])
        )
        
        return html
    
    def send_test_email(self) -> bool:
        """Send a test email to verify configuration"""
        try:
            app_logger.info("📧 Sending test email...")
            
            message = MIMEText("TechPulse Agent is configured correctly! ✅\n\nYour daily intelligence reports will look much better than this test email!")
            message['Subject'] = "🤖 TechPulse Agent - Test Email"
            message['From'] = self.sender_email
            message['To'] = self.recipient_email
            
            # Send with improved error handling
            server = None
            try:
                server = smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=30)
                server.set_debuglevel(0)  # Disable debug output
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)
                app_logger.info("✅ Test email sent successfully")
                return True
            finally:
                if server:
                    try:
                        server.quit()
                    except:
                        pass
            
        except smtplib.SMTPAuthenticationError as e:
            app_logger.error(f"❌ Gmail authentication failed: {e}")
            app_logger.error("💡 Troubleshooting tips:")
            app_logger.error("   1. Make sure 2-Factor Authentication is enabled on your Google account")
            app_logger.error("   2. Generate an App Password at: https://myaccount.google.com/apppasswords")
            app_logger.error("   3. Use the App Password (not your regular password)")
            app_logger.error("   4. Remove any spaces or quotes from GMAIL_APP_PASSWORD in .env")
            return False
        except smtplib.SMTPException as e:
            app_logger.error(f"❌ SMTP error: {e}")
            return False
        except Exception as e:
            app_logger.error(f"❌ Error sending test email: {e}")
            return False
