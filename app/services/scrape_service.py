# app/services/scrape_service.py
from typing import List, Dict, Any
from app.scraper.google_scraper import scrape_topic, scrape_and_store

def run_scrape_and_return_articles(topic: str, max_results: int = 5, driver_path: str = None, headless: bool = True) -> Dict[str, Any]:
    """
    High-level service used by FastAPI handlers.
    - Calls scraper and stores to DB (via scrape_and_store)
    - Returns a summary dict which can be returned directly by an API endpoint
    """
    result = scrape_and_store(topic=topic, max_results=max_results, driver_path=driver_path, headless=headless)
    return result


def fetch_articles_in_memory(topic: str, max_results: int = 5, driver_path: str = None, headless: bool = True) -> List[Dict]:
    """
    If you want to just get scraped article objects without storing,
    call scrape_topic directly.
    """
    return scrape_topic(topic=topic, max_results=max_results, driver_path=driver_path, headless=headless)
