from fastapi import FastAPI
from app.core.database import Base, engine
from app.models import user, organization, org_member

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Event Planner API running (SQLite)"}

