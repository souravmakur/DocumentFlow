from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.db.session import get_db
from app.api.users import router as users_router

app = FastAPI(
    title="DocumentFlow API",
    description="Document Management and Approval System",
    version="1.0.0"
)

app.include_router(users_router, prefix="/api/v1")


@app.get("/")
def home():
    return {"message": "Welcome to DocumentFlow API"}


@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "status": "Database connected successfully"
    }