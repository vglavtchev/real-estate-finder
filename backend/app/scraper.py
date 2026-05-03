import asyncio
import random
from playwright.async_api import async_playwright
from playwright_stealth import Stealth
from .database import SessionLocal
from . import models
from datetime import datetime

class RealEstateScraper:
    def __init__(self, user_data_dir="./user_data"):
        self.user_data_dir = user_data_dir

    async def _fuzz_delay(self, min_delay=1, max_delay=3):
        await asyncio.sleep(random.uniform(min_delay, max_delay))

    async def scrape_zillow(self, zip_code="94546"):
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                self.user_data_dir,
                headless=True,
                args=["--disable-blink-features=AutomationControlled"]
            )
            page = await context.new_page()
            await Stealth().apply_stealth_async(page)
            
            search_url = f"https://www.zillow.com/homes/{zip_code}_rb/"
            print(f"[{datetime.now()}] Navigating to Zillow: {search_url}")
            
            await page.goto(search_url)
            await self._fuzz_delay(5, 10)
            
            listings = await page.query_selector_all("article")
            results = []
            
            for listing in listings:
                try:
                    price_elem = await listing.query_selector("[data-test='property-card-price'], .PropertyCardFrame__StyledPrice-sc-16ks9ba-1")
                    addr_elem = await listing.query_selector("[data-test='property-card-addr'], address")
                    link_elem = await listing.query_selector("a[data-test='property-card-link'], a.property-card-link")
                    
                    if price_elem and addr_elem:
                        price_text = await price_elem.inner_text()
                        address = await addr_elem.inner_text()
                        url_attr = await link_elem.get_attribute("href")
                        
                        clean_price = "".join(filter(str.isdigit, price_text.split('.')[0]))
                        
                        if clean_price:
                            results.append({
                                "id": f"z-{hash(address)}",
                                "source": "zillow",
                                "address": address,
                                "price": float(clean_price),
                                "url": url_attr if url_attr.startswith('http') else f"https://www.zillow.com{url_attr}"
                            })
                except Exception:
                    pass
            
            await context.close()
            return results

    async def scrape_redfin(self, zip_code="94546"):
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                self.user_data_dir,
                headless=True,
                args=["--disable-blink-features=AutomationControlled"]
            )
            page = await context.new_page()
            await Stealth().apply_stealth_async(page)
            
            # Redfin often uses a different URL structure for direct search
            search_url = f"https://www.redfin.com/search/location?q={zip_code}"
            print(f"[{datetime.now()}] Navigating to Redfin: {search_url}")
            
            await page.goto(search_url)
            await self._fuzz_delay(5, 10)
            
            # If redirected to a results page
            listings = await page.query_selector_all(".HomeCardContainer, [data-rf-test-id='home-card']")
            results = []
            
            for listing in listings:
                try:
                    price_elem = await listing.query_selector(".homecardV2Price, .price-display")
                    addr_elem = await listing.query_selector(".homeAddressV2, .address")
                    link_elem = await listing.query_selector("a.link-and-anchor, a[href*='/CA/']")
                    
                    if price_elem and addr_elem:
                        price_text = await price_elem.inner_text()
                        address = await addr_elem.inner_text()
                        url_attr = await link_elem.get_attribute("href")
                        
                        clean_price = "".join(filter(str.isdigit, price_text.split('.')[0]))
                        
                        if clean_price:
                            results.append({
                                "id": f"r-{hash(address)}",
                                "source": "redfin",
                                "address": address,
                                "price": float(clean_price),
                                "url": f"https://www.redfin.com{url_attr}"
                            })
                except Exception:
                    pass
            
            await context.close()
            return results

    async def fetch_property_details(self, property_url, source):
        """Visits individual property page to get full description."""
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                self.user_data_dir,
                headless=True
            )
            page = await context.new_page()
            await Stealth().apply_stealth_async(page)
            await page.goto(property_url)
            await self._fuzz_delay(3, 7)
            
            description = ""
            if source == "zillow":
                desc_elem = await page.query_selector(".hdp-description-text, [data-test-id='hdp-description-text']")
                if desc_elem:
                    description = await desc_elem.inner_text()
            elif source == "redfin":
                desc_elem = await page.query_selector(".remarks")
                if desc_elem:
                    description = await desc_elem.inner_text()
            
            await context.close()
            return description

    async def run_full_sync(self, zip_code="94546"):
        db = SessionLocal()
        try:
            print(f"[{datetime.now()}] Starting full sync for {zip_code}")
            z_results = await self.scrape_zillow(zip_code)
            r_results = await self.scrape_redfin(zip_code)
            
            all_results = z_results + r_results
            for res in all_results:
                prop = db.query(models.Property).filter(models.Property.id == res["id"]).first()
                if not prop:
                    prop = models.Property(**res)
                    db.add(prop)
                    db.commit() # Commit new property first
                    
                    # Store price history
                    history = models.PriceHistory(property_id=prop.id, price=prop.price)
                    db.add(history)
                else:
                    if prop.price != res["price"]:
                        prop.price = res["price"]
                        history = models.PriceHistory(property_id=prop.id, price=prop.price)
                        db.add(history)
                    prop.last_seen = datetime.utcnow()
            
            db.commit()
            print(f"[{datetime.now()}] DB Sync complete. Total: {len(all_results)}")
        except Exception as e:
            print(f"[{datetime.now()}] Error during sync: {e}")
        finally:
            db.close()
