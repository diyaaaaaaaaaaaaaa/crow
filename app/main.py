# app/main.py

from fastapi import FastAPI, HTTPException
from typing import List

from app.services.scrape_service import run_scrape_and_return_articles
from app.database import SessionLocal
from app.models import Topic, Article
from app.schemas import ArticleOut

app = FastAPI(title="Smart Web Researcher")


# -------------------------------
# 1) SCRAPE ENDPOINT
# -------------------------------

@app.get("/scrape")
def scrape(topic: str, max_results: int = 5):
    if not topic:
        raise HTTPException(status_code=400, detail="Topic is required")

    result = run_scrape_and_return_articles(
        topic=topic,
        max_results=max_results,
        driver_path="chromedriver.exe",
        headless=True
    )

    return {
        "message": "Scrape completed",
        "topic": topic,
        "scraped_articles": result["scraped"],
        "added_to_database": result["added"],
    }


# -------------------------------
# 2) GET ARTICLES FROM DATABASE
# -------------------------------

@app.get("/articles", response_model=List[ArticleOut])
def get_articles(topic: str):
    db = SessionLocal()

    try:
        topic_row = db.query(Topic).filter(Topic.name == topic).first()
        if not topic_row:
            return []

        articles = db.query(Article).filter(
            Article.topic_id == topic_row.id
        ).order_by(Article.scraped_at.desc()).all()

        return articles

    finally:
        db.close()


# -------------------------------
# 3) SUMMARY ENDPOINT (Simple)
# -------------------------------

from app.models import Article  # reuse model
from app.database import SessionLocal

@app.get("/summary")
def summary(topic: str):
    db = SessionLocal()

    try:
        topic_row = db.query(Topic).filter(Topic.name == topic).first()
        if not topic_row:
            raise HTTPException(status_code=404, detail="Topic not found")

        articles = db.query(Article).filter(
            Article.topic_id == topic_row.id
        ).all()

        if not articles:
            raise HTTPException(status_code=404, detail="No articles to summarize")

        # Simple summarizer placeholder
        combined_text = " ".join(a.content for a in articles)

        # naive summary for now:
        summary_points = combined_text[:700]  # we replace this later with AI agent

        return {
            "topic": topic,
            "summary": summary_points
        }

    finally:
        db.close()


# -------------------------------
# 4) Q&A ENDPOINT (Simple)
# -------------------------------

@app.get("/ask")
def ask(topic: str, question: str):
    return {
        "topic": topic,
        "question": question,
        "answer": "AI agent placeholder. Full Q&A comes after agent integration."
    }
