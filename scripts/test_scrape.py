import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.scraper.google_scraper import scrape_topic

articles = scrape_topic(
    topic="Blockchain regulation in India",
    driver_path="chromedriver.exe",
    headless=False
)

print("\nSCRAPED ARTICLES:\n")
for a in articles:
    print("TITLE:", a["title"])
    print("URL:", a["url"])
    print("CONTENT (first 200 chars):", a["content"][:200])
    print("-" * 60)

print("Number of articles scraped:", len(articles))
for a in articles:
    print(a["title"])