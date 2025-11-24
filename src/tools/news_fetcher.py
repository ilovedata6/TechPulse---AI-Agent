"""
News Fetcher Tool
Fetches latest AI/ML news from multiple sources
"""

import requests
from typing import List, Dict
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
from src.utils.logger import app_logger
from src.utils.config import config

class NewsFetcher:
    """Fetches tech news from various sources"""
    
    def __init__(self):
        self.api_key = config.get_env('NEWS_API_KEY')
        self.base_url = "https://newsapi.org/v2/everything"
        
    def fetch_ai_news(self) -> List[Dict]:
        """Fetch AI/ML related news"""
        try:
            app_logger.info("🗞️  Fetching AI/ML news...")
            
            topics = config.get('tech_news.topics', [])
            keywords = ' OR '.join(topics)
            
            yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
            
            params = {
                'q': keywords,
                'from': yesterday,
                'sortBy': 'publishedAt',
                'language': 'en',
                'pageSize': 10,
                'apiKey': self.api_key
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            articles = data.get('articles', [])
            
            formatted_news = []
            for article in articles[:5]:
                formatted_news.append({
                    'title': article.get('title', 'N/A'),
                    'description': article.get('description', 'N/A'),
                    'url': article.get('url', '#'),
                    'source': article.get('source', {}).get('name', 'Unknown'),
                    'published_at': article.get('publishedAt', '')
                })
            
            app_logger.info(f"✅ Fetched {len(formatted_news)} news articles")
            return formatted_news
            
        except requests.exceptions.RequestException as e:
            app_logger.error(f"❌ Error fetching news: {e}")
            return []
        except Exception as e:
            app_logger.error(f"❌ Unexpected error in news fetcher: {e}")
            return []
    
    def fetch_github_trending(self) -> List[Dict]:
        """Fetch trending GitHub repositories"""
        try:
            app_logger.info("🐙 Fetching GitHub trending repositories...")
            
            url = "https://api.github.com/search/repositories"
            
            # Search for ML/AI repos with recent activity
            yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
            
            params = {
                'q': f'machine-learning OR artificial-intelligence created:>{yesterday}',
                'sort': 'stars',
                'order': 'desc',
                'per_page': 5
            }
            
            headers = {}
            github_token = config.get_env('GITHUB_TOKEN')
            if github_token:
                headers['Authorization'] = f'token {github_token}'
            
            response = requests.get(url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            repos = data.get('items', [])
            
            trending = []
            for repo in repos:
                trending.append({
                    'name': repo.get('full_name', 'N/A'),
                    'description': repo.get('description', 'No description'),
                    'url': repo.get('html_url', '#'),
                    'stars': repo.get('stargazers_count', 0),
                    'language': repo.get('language', 'Unknown')
                })
            
            app_logger.info(f"✅ Fetched {len(trending)} trending repositories")
            return trending
            
        except requests.exceptions.RequestException as e:
            app_logger.error(f"❌ Error fetching GitHub trending: {e}")
            return []
        except Exception as e:
            app_logger.error(f"❌ Unexpected error in GitHub fetcher: {e}")
            return []
    
    def fetch_arxiv_papers(self) -> List[Dict]:
        """Fetch latest AI/ML papers from ArXiv"""
        try:
            app_logger.info("📄 Fetching ArXiv papers...")
            
            base_url = "http://export.arxiv.org/api/query"
            
            # Search for recent AI/ML papers
            search_query = "cat:cs.AI OR cat:cs.LG OR cat:cs.CL OR cat:cs.CV"
            
            params = {
                'search_query': search_query,
                'start': 0,
                'max_results': 5,
                'sortBy': 'submittedDate',
                'sortOrder': 'descending'
            }
            
            response = requests.get(base_url, params=params, timeout=10)
            response.raise_for_status()
            
            # Parse XML response
            soup = BeautifulSoup(response.content, 'xml')
            entries = soup.find_all('entry')
            
            papers = []
            for entry in entries:
                papers.append({
                    'title': entry.find('title').text.strip(),
                    'authors': ', '.join([author.find('name').text for author in entry.find_all('author')[:3]]),
                    'summary': entry.find('summary').text.strip()[:200] + '...',
                    'url': entry.find('id').text.strip(),
                    'published': entry.find('published').text.strip()[:10]
                })
            
            app_logger.info(f"✅ Fetched {len(papers)} research papers")
            return papers
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching ArXiv papers: {e}")
            return []

    def get_all_news(self) -> Dict:
        """Fetch all news sources"""
        return {
            'tech_news': self.fetch_ai_news(),
            'github_trending': self.fetch_github_trending(),
            'arxiv_papers': self.fetch_arxiv_papers()
        }
