
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="FlowerGram API")

# --- نماذج البيانات ---
class User(BaseModel):
    id: int
    username: str
    email: str

class FlowerPost(BaseModel):
    id: int
    user_id: int
    caption: str
    media_url: str
    created_at: datetime = Field(default_factory=datetime.now)

# --- قاعدة بيانات مؤقتة ---
users_db = []
posts_db = []

# --- نقاط الاتصال (Endpoints) ---
@app.post("/users/")
def create_user(user: User):
    users_db.append(user)
    return user

@app.post("/posts/")
def create_post(post: FlowerPost):
    posts_db.append(post)
    return post

@app.get("/posts/")
def get_all_posts():
    return posts_db

@app.get("/")
def read_root():
    return {"message": "مرحباً بك في تطبيق عالم الورود FlowerGram!"}
