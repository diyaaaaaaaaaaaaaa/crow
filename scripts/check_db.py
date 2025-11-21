import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.database import SessionLocal
from app.models import Topic, Article

db = SessionLocal()

topics = db.query(Topic).all()
articles = db.query(Article).all()

print("TOPICS:")
for t in topics:
    print(t.id, t.name)

print("\nARTICLES:")
for a in articles:
    print(a.id, a.title[:60], a.url)
