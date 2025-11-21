# app/scraper/google_scraper.py

import time
from typing import List, Dict, Optional
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.chrome.options import Options

from app.utils.cleaner import clean_text
from app.models import Topic, Article
from app.database import SessionLocal, engine, Base

Base.metadata.create_all(bind=engine)


def _create_driver(headless: bool = True, driver_path: Optional[str] = None) -> webdriver.Chrome:
    chrome_options = Options()

    if headless:
        chrome_options.add_argument("--headless=new")

    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--log-level=3")
    chrome_options.add_argument("--window-size=1920,1080")

    chrome_options.add_argument(
        "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
    )

    service = ChromeService(executable_path=driver_path) if driver_path else ChromeService()
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.set_page_load_timeout(30)
    return driver


def _extract_article_from_page(driver: webdriver.Chrome) -> Dict:
    # Extract article title
    title = ""
    try:
        h1 = driver.find_elements(By.TAG_NAME, "h1")
        if h1:
            title = h1[0].text.strip()
    except:
        title = ""

    if not title:
        try:
            title = driver.title or ""
        except:
            title = ""

    # Extract article text
    paragraphs = []
    try:
        p_elems = driver.find_elements(By.TAG_NAME, "p")
        for p in p_elems:
            txt = p.text.strip()
            if txt:
                paragraphs.append(txt)
    except:
        try:
            body = driver.find_element(By.TAG_NAME, "body")
            paragraphs.append(body.text)
        except:
            paragraphs = []

    content = clean_text("\n\n".join(paragraphs))

    return {
        "title": title,
        "url": driver.current_url,
        "content": content,
        "scraped_at": datetime.utcnow()
    }


def scrape_topic(topic: str, max_results: int = 5, driver_path: Optional[str] = None, headless: bool = True) -> List[Dict]:
    query = f"{topic} news"
    search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}&hl=en"

    driver = None
    results = []

    try:
        driver = _create_driver(headless=headless, driver_path=driver_path)
        driver.get(search_url)

        # Wait for page to load
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
        except TimeoutException:
            return results

        # PRIMARY SELECTOR — reliable organic result container
        links = []
        try:
            # Newer Google layout: organic results inside `div.yuRUbf > a`
            containers = driver.find_elements(By.CSS_SELECTOR, "div.yuRUbf > a")
            for c in containers:
                href = c.get_attribute("href")
                if href and href.startswith("http"):
                    links.append(href)
                if len(links) >= max_results:
                    break
        except:
            pass

        # BACKUP SELECTOR — older layout
        if len(links) == 0:
            try:
                h3s = driver.find_elements(By.CSS_SELECTOR, "a h3")
                for h in h3s:
                    parent = h.find_element(By.XPATH, "..")
                    href = parent.get_attribute("href")
                    if href and href.startswith("http"):
                        links.append(href)
                    if len(links) >= max_results:
                        break
            except:
                pass

        # Visit each link and extract content
        for link in links:
            try:
                driver.get(link)
                time.sleep(1.2)

                try:
                    WebDriverWait(driver, 6).until(
                        EC.presence_of_element_located((By.TAG_NAME, "body"))
                    )
                except:
                    pass

                article = _extract_article_from_page(driver)

                if article["content"] and len(article["content"]) > 40:
                    results.append(article)

            except:
                continue

    finally:
        if driver:
            driver.quit()

    return results


def scrape_and_store(topic: str, max_results: int = 5, driver_path: Optional[str] = None, headless: bool = True) -> Dict:
    scraped = scrape_topic(topic, max_results=max_results, driver_path=driver_path, headless=headless)

    db = SessionLocal()
    try:
        topic_row = db.query(Topic).filter(Topic.name == topic).first()
        if not topic_row:
            topic_row = Topic(name=topic)
            db.add(topic_row)
            db.commit()
            db.refresh(topic_row)

        added = 0

        for art in scraped:
            existing = db.query(Article).filter(Article.url == art["url"]).first()
            if existing:
                continue

            row = Article(
                topic_id=topic_row.id,
                title=art["title"],
                url=art["url"],
                content=art["content"],
                scraped_at=art["scraped_at"]
            )
            db.add(row)
            added += 1

        db.commit()

    except:
        db.rollback()
        raise

    finally:
        db.close()

    return {
        "topic": topic,
        "scraped": len(scraped),
        "added": added
    }
