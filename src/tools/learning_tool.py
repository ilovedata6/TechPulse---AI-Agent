"""
Learning Tool
Discovers new courses, tutorials, and learning resources
"""

import requests
from typing import List, Dict
from datetime import datetime
from src.utils.logger import app_logger
from src.utils.config import config

class LearningTool:
    """Discovers learning resources for AI/ML"""
    
    def __init__(self):
        self.topics = config.get('learning.topics', ['machine learning'])
        
    def get_learning_resources(self) -> List[Dict]:
        """Get curated learning resources"""
        try:
            app_logger.info("📚 Fetching learning resources...")
            
            resources = []
            
            # Get Hacker News posts about learning
            hn_resources = self._fetch_hackernews_learning()
            resources.extend(hn_resources)
            
            # Add curated resources
            curated = self._get_curated_resources()
            resources.extend(curated)
            
            app_logger.info(f"✅ Found {len(resources)} learning resources")
            return resources[:5]
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching learning resources: {e}")
            return []
    
    def _fetch_hackernews_learning(self) -> List[Dict]:
        """Fetch learning-related posts from Hacker News"""
        try:
            # Get top stories
            url = "https://hacker-news.firebaseio.com/v0/topstories.json"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            story_ids = response.json()[:30]
            
            learning_posts = []
            keywords = ['tutorial', 'course', 'learn', 'guide', 'introduction', 'getting started']
            
            for story_id in story_ids[:10]:  # Check first 10
                story_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
                story_response = requests.get(story_url, timeout=5)
                
                if story_response.status_code == 200:
                    story = story_response.json()
                    title = story.get('title', '').lower()
                    
                    if any(keyword in title for keyword in keywords):
                        learning_posts.append({
                            'title': story.get('title', 'N/A'),
                            'url': story.get('url', f"https://news.ycombinator.com/item?id={story_id}"),
                            'score': story.get('score', 0),
                            'source': 'Hacker News'
                        })
            
            return learning_posts[:3]
            
        except Exception as e:
            app_logger.error(f"❌ Error fetching HN learning posts: {e}")
            return []
    
    def _get_curated_resources(self) -> List[Dict]:
        """Get curated learning resources"""
        try:
            # Static curated list - updated regularly
            curated = [
                {
                    'title': 'Fast.ai Practical Deep Learning for Coders',
                    'url': 'https://course.fast.ai/',
                    'type': 'Course',
                    'level': 'Intermediate',
                    'free': True,
                    'source': 'Fast.ai'
                },
                {
                    'title': 'DeepLearning.AI - Short Courses',
                    'url': 'https://www.deeplearning.ai/short-courses/',
                    'type': 'Course',
                    'level': 'All Levels',
                    'free': True,
                    'source': 'DeepLearning.AI'
                },
                {
                    'title': 'LangChain Documentation',
                    'url': 'https://python.langchain.com/docs/get_started/introduction',
                    'type': 'Documentation',
                    'level': 'Intermediate',
                    'free': True,
                    'source': 'LangChain'
                }
            ]
            
            return curated
            
        except Exception as e:
            app_logger.error(f"❌ Error getting curated resources: {e}")
            return []
    
    def get_tool_recommendations(self) -> List[Dict]:
        """Get recommended tools and libraries"""
        try:
            app_logger.info("🔧 Fetching tool recommendations...")
            
            tools = [
                {
                    'name': 'LangChain',
                    'description': 'Framework for developing LLM applications',
                    'category': 'LLM Development',
                    'url': 'https://github.com/langchain-ai/langchain',
                    'why_useful': 'Essential for building AI agents and LLM apps'
                },
                {
                    'name': 'Hugging Face Transformers',
                    'description': 'State-of-the-art ML models',
                    'category': 'NLP/ML',
                    'url': 'https://github.com/huggingface/transformers',
                    'why_useful': 'Access to thousands of pre-trained models'
                },
                {
                    'name': 'Weights & Biases',
                    'description': 'ML experiment tracking',
                    'category': 'MLOps',
                    'url': 'https://wandb.ai/',
                    'why_useful': 'Track and visualize ML experiments'
                },
                {
                    'name': 'Streamlit',
                    'description': 'Build ML web apps quickly',
                    'category': 'Web Dev',
                    'url': 'https://streamlit.io/',
                    'why_useful': 'Rapid prototyping of ML demos'
                }
            ]
            
            app_logger.info(f"✅ Recommended {len(tools)} tools")
            return tools
            
        except Exception as e:
            app_logger.error(f"❌ Error getting tool recommendations: {e}")
            return []
    
    def get_youtube_tutorials(self) -> List[Dict]:
        """Get relevant YouTube tutorials"""
        try:
            app_logger.info("🎥 Fetching YouTube tutorials...")
            
            # Curated list of quality AI/ML YouTube channels
            channels = [
                {
                    'channel': 'Andrej Karpathy',
                    'latest': 'Neural Networks: Zero to Hero',
                    'url': 'https://www.youtube.com/@AndrejKarpathy',
                    'focus': 'Deep Learning fundamentals'
                },
                {
                    'channel': 'StatQuest',
                    'latest': 'ML concepts explained simply',
                    'url': 'https://www.youtube.com/@statquest',
                    'focus': 'Statistics & ML concepts'
                },
                {
                    'channel': 'Two Minute Papers',
                    'latest': 'Latest AI research summaries',
                    'url': 'https://www.youtube.com/@TwoMinutePapers',
                    'focus': 'Research paper reviews'
                }
            ]
            
            return channels
            
        except Exception as e:
            app_logger.error(f"❌ Error getting YouTube tutorials: {e}")
            return []
