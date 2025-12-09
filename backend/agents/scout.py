import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
from textblob import TextBlob
from typing import List, Dict, Any
from gov_graph_system.config import SCOUT_PROMPT

class ScoutAgent:
    """
    ScoutAgent: Performs web scraping and sentiment analysis (NFI-lite).
    """
    def __init__(self):
        self.ddgs = DDGS()

    def search_news(self, topic: str, max_results: int = 5) -> List[Dict[str, str]]:
        """
        Search for news articles using DuckDuckGo.
        """
        results = self.ddgs.text(f"{topic} news", max_results=max_results)
        return results

    def analyze_sentiment(self, text: str) -> Dict[str, float]:
        """
        Analyze sentiment using TextBlob.
        Returns Polarity (-1 to 1) and Subjectivity (0 to 1).
        """
        blob = TextBlob(text)
        return {
            "polarity": blob.sentiment.polarity,
            "subjectivity": blob.sentiment.subjectivity
        }

    def run_mission(self, topic: str) -> Dict[str, Any]:
        """
        Execute the full scout mission: Search -> Scrape -> Analyze.
        """
        search_results = self.search_news(topic)
        mission_report = {
            "topic": topic,
            "articles": [],
            "overall_sentiment": 0.0
        }
        
        total_polarity = 0
        count = 0

        for res in search_results:
            url = res.get('href')
            title = res.get('title')
            
            try:
                # Simple scrape
                page = requests.get(url, timeout=5)
                soup = BeautifulSoup(page.content, 'html.parser')
                # Extract main text (very basic extraction)
                paragraphs = soup.find_all('p')
                article_text = " ".join([p.get_text() for p in paragraphs])
                
                sentiment = self.analyze_sentiment(article_text)
                
                mission_report["articles"].append({
                    "title": title,
                    "url": url,
                    "sentiment": sentiment
                })
                
                total_polarity += sentiment['polarity']
                count += 1
                
            except Exception as e:
                print(f"Failed to scrape {url}: {e}")
                continue
                
        if count > 0:
            mission_report["overall_sentiment"] = total_polarity / count
            
        return mission_report
