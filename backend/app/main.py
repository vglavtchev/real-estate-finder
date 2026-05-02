from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, database, schemas, scraper, scheduler
from typing import List

app = FastAPI(title="Real Estate Finder API")

# Initialize DB
models.Base.metadata.create_all(bind=database.engine)

# Start Scheduler on Startup
@app.on_event("startup")
async def startup_event():
    scheduler.start_scheduler()

@app.get("/")
async def root():
    return {"status": "online", "message": "Real Estate Finder API"}

@app.post("/searches/", response_model=schemas.SavedSearch)
def create_search(search: schemas.SavedSearchCreate, db: Session = Depends(database.get_db)):
    db_search = models.SavedSearch(**search.dict())
    db.add(db_search)
    db.commit()
    db.refresh(db_search)
    # Register with APScheduler
    scheduler.schedule_search(db_search.id, db_search.cadence)
    return db_search

@app.get("/searches/", response_model=List[schemas.SavedSearch])
def get_searches(db: Session = Depends(database.get_db)):
    return db.query(models.SavedSearch).all()

@app.get("/properties/", response_model=List[schemas.Property])
def get_properties(db: Session = Depends(database.get_db)):
    return db.query(models.Property).order_by(models.Property.first_seen.desc()).all()

@app.get("/trends/{zip_code}")
def get_trends(zip_code: str, db: Session = Depends(database.get_db)):
    return db.query(models.MarketTrend).filter(models.MarketTrend.zip_code == zip_code).all()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
