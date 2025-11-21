from datetime import datetime
from pydantic import BaseModel


# -------------------- Topic Schemas --------------------

class TopicCreate(BaseModel):
    name: str


class TopicOut(BaseModel):
    id: int
    name: str
    timestamp: datetime

    class Config:
        orm_mode = True


# -------------------- Article Schemas --------------------

class ArticleOut(BaseModel):
    id: int
    topic_id: int
    title: str
    url: str
    content: str
    scraped_at: datetime

    class Config:
        orm_mode = True


# -------------------- Interaction (optional) --------------------

class QuestionInput(BaseModel):
    topic: str
    question: str
