from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, database, schemas, scraper, scheduler, ollama_client
from typing import List
import asyncio
from datetime import datetime

app = FastAPI(title="Real Estate Finder API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=database.engine)

async def deep_analyze_properties():
    """Background task to fetch details and analyze with Gemma."""
    db = database.SessionLocal()
    scr = scraper.RealEstateScraper()
    ai = ollama_client.AIAnalyzer()
    
    # Find properties needing analysis
    props = db.query(models.Property).filter(models.Property.ai_insights == None).limit(5).all()
    
    for prop in props:
        print(f"Deep analyzing: {prop.address}")
        # 1. Fetch description if missing
        if not prop.description:
            description = await scr.fetch_property_details(prop.url, prop.source)
            prop.description = description
            db.commit()
        
        # 2. AI Analysis
        if prop.description:
            insights = await ai.analyze_description(prop.description)
            prop.ai_insights = insights
            db.commit()
            print(f"Analysis complete for {prop.address}")
            
    db.close()

@app.on_event("startup")
async def startup_event():
    scheduler.start_scheduler()
    # Optional: Periodically trigger deep analysis
    async def analysis_loop():
        while True:
            await deep_analyze_properties()
            await asyncio.sleep(60) # Wait a minute before next batch
    asyncio.create_task(analysis_loop())

@app.get("/")
async def root():
    return {"status": "online", "message": "Real Estate Finder API"}

@app.post("/scrape/{zip_code}")
async def trigger_scrape(zip_code: str, background_tasks: BackgroundTasks):
    s = scraper.RealEstateScraper()
    background_tasks.add_task(s.run_full_sync, zip_code)
    return {"message": f"Scrape triggered for {zip_code}"}

@app.post("/searches/", response_model=schemas.SavedSearch)
def create_search(search: schemas.SavedSearchCreate, db: Session = Depends(database.get_db)):
    db_search = models.SavedSearch(**search.dict())
    db.add(db_search)
    db.commit()
    db.refresh(db_search)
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
    uvicorn.run(app, host="0.0.0.0", port=8080)
