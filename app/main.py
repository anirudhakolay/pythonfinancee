from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, crud, database
from .routers import transactions, analytics
from .database import engine, get_db

# Create the DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Tracker API",
    description="A Python-powered finance tracking system backend.",
    version="1.0.0"
)

# Include Routers
app.include_router(transactions.router)
app.include_router(analytics.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Finance Tracker API", "docs": "/docs"}

# Setup / Auth Helper for testing
@app.post("/setup/user", response_model=schemas.UserResponse, tags=["Setup"])
def create_initial_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Create a new user to test the system."""
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    return crud.create_user(db=db, user=user)
