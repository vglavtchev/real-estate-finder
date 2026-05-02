from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import random
import asyncio
from datetime import datetime, timedelta

scheduler = AsyncIOScheduler()

async def run_search_job(search_id):
    # Fuzz the start time by up to 15 minutes
    jitter_minutes = random.randint(0, 15)
    print(f"[{datetime.now()}] Job for search {search_id} triggered. Sleeping for {jitter_minutes} minutes for jitter...")
    await asyncio.sleep(jitter_minutes * 60)
    
    # Trigger scraping and AI analysis
    print(f"[{datetime.now()}] Starting search for ID: {search_id}")
    # TODO: Connect to DB and Scraper

def schedule_search(search_id, cadence):
    # cadence: "daily", "weekly", etc.
    if cadence == "daily":
        trigger = CronTrigger(hour=random.randint(7, 10), minute=random.randint(0, 59))
    elif cadence == "weekly":
        trigger = CronTrigger(day_of_week=random.randint(0, 6), hour=random.randint(7, 10))
    else:
        trigger = CronTrigger(hour=0, minute=0) # Default
        
    scheduler.add_job(run_search_job, trigger, args=[search_id], id=f"search_{search_id}", replace_existing=True)

def start_scheduler():
    scheduler.start()
