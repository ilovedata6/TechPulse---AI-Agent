"""
Job Scraper Tool
Searches for AI/ML job opportunities
"""

import requests
from typing import List, Dict
from datetime import datetime, timedelta
from src.utils.logger import app_logger
from src.utils.config import config

class JobScraper:
    """Scrapes job postings for AI/ML positions"""
    
    def __init__(self):
        self.keywords = config.get('jobs.keywords', ['AI Engineer', 'ML Engineer'])
        
    def search_jobs(self) -> List[Dict]:
        """Search for AI/ML jobs"""
        try:
            app_logger.info("💼 Searching for AI/ML job opportunities...")
            
            all_jobs = []
            
            # Search GitHub Jobs API alternative (using Remotive API)
            remote_jobs = self._search_remotive_jobs()
            all_jobs.extend(remote_jobs)
            
            # Add more job sources here
            # freelance_jobs = self._search_freelance_platforms()
            # all_jobs.extend(freelance_jobs)
            
            app_logger.info(f"✅ Found {len(all_jobs)} job opportunities")
            return all_jobs[:5]  # Return top 5
            
        except Exception as e:
            app_logger.error(f"❌ Error searching jobs: {e}")
            return []
    
    def _search_remotive_jobs(self) -> List[Dict]:
        """Search remote jobs from Remotive"""
        try:
            url = "https://remotive.com/api/remote-jobs"
            
            params = {
                'category': 'software-dev',
                'limit': 10
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            jobs_list = data.get('jobs', [])
            
            filtered_jobs = []
            for job in jobs_list:
                title = job.get('title', '').lower()
                description = job.get('description', '').lower()
                
                # Filter for AI/ML related jobs
                ai_keywords = ['machine learning', 'ai', 'artificial intelligence', 'ml engineer', 'data scientist', 'nlp', 'computer vision']
                
                if any(keyword in title or keyword in description for keyword in ai_keywords):
                    filtered_jobs.append({
                        'title': job.get('title', 'N/A'),
                        'company': job.get('company_name', 'Unknown'),
                        'location': job.get('candidate_required_location', 'Remote'),
                        'url': job.get('url', '#'),
                        'posted_date': job.get('publication_date', 'N/A'),
                        'salary': job.get('salary', 'Not specified'),
                        'job_type': job.get('job_type', 'Full-time')
                    })
            
            return filtered_jobs[:5]
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching Remotive jobs: {e}")
            return []
    
    def get_freelance_rates(self) -> Dict:
        """Get average freelance rates for AI/ML work"""
        try:
            app_logger.info("💰 Fetching freelance rate information...")
            
            # This is static data - in production, you'd scrape from Upwork/Fiverr APIs
            rates = {
                'hourly_rates': {
                    'junior': {'min': 15, 'max': 30, 'currency': 'USD'},
                    'mid_level': {'min': 30, 'max': 60, 'currency': 'USD'},
                    'senior': {'min': 60, 'max': 150, 'currency': 'USD'}
                },
                'project_rates': {
                    'small': {'min': 500, 'max': 2000, 'currency': 'USD'},
                    'medium': {'min': 2000, 'max': 10000, 'currency': 'USD'},
                    'large': {'min': 10000, 'max': 50000, 'currency': 'USD'}
                },
                'in_demand_skills': [
                    'LangChain',
                    'GPT/LLM Integration',
                    'Computer Vision',
                    'NLP',
                    'MLOps',
                    'PyTorch/TensorFlow'
                ]
            }
            
            app_logger.info("✅ Fetched freelance rate information")
            return rates
            
        except Exception as e:
            app_logger.error(f"❌ Error getting freelance rates: {e}")
            return {}
    
    def get_local_market_insights(self) -> Dict:
        """Get insights about local (Pakistan) AI/ML market"""
        try:
            app_logger.info("🇵🇰 Fetching local market insights...")
            
            insights = {
                'average_salary_pkr': {
                    'junior': '80,000 - 150,000',
                    'mid_level': '150,000 - 300,000',
                    'senior': '300,000 - 600,000+'
                },
                'top_hiring_companies': [
                    'Arbisoft',
                    'Systems Limited',
                    'NetSol Technologies',
                    'Contour Software',
                    'Tech Valley'
                ],
                'growing_sectors': [
                    'FinTech',
                    'HealthTech',
                    'E-commerce',
                    'EdTech'
                ],
                'skill_demand': [
                    'Python',
                    'Machine Learning',
                    'Deep Learning',
                    'AWS/Cloud',
                    'Data Engineering'
                ]
            }
            
            app_logger.info("✅ Fetched local market insights")
            return insights
            
        except Exception as e:
            app_logger.error(f"❌ Error getting market insights: {e}")
            return {}
