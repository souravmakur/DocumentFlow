from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.db.session import get_db

app = FastAPI(
    title="DocumentFlow API",
    description="Document Management and Approval System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to DocumentFlow API"}


@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "status": "Database connected successfully"
    }