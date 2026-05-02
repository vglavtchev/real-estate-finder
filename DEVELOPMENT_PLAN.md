# Development Plan - Real Estate Finder

## Status
- [x] Project Structure Initialized
- [x] Backend FastAPI Scaffold
- [x] Database Models (SQLAlchemy)
- [x] Scraper Scaffold (Playwright + Stealth)
- [x] AI Integration (Ollama/Gemma)
- [x] Scheduler Logic (APScheduler + Jitter)
- [x] Frontend Scaffold (React + TypeScript)
- [ ] TimesFM Integration
- [ ] OpenClaw Fallback Scraper
- [ ] Detailed Zillow/Redfin Search Parsers
- [ ] Google Login Persistence Flow

## Next Steps
1. **Initialize TimesFM:** Set up a local Python environment for TimesFM and implement the `MarketTrend` prediction logic.
2. **Implement Scraper Parsers:** Fill in the `scrape_zillow` and `scrape_redfin` methods with actual selector logic.
3. **Frontend API Integration:** Connect React components to FastAPI endpoints for managing searches and viewing trends.
4. **Initial Login:** Run Playwright in headed mode to allow for manual Google login to persist session.
