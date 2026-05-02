import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        # Using persistent context to save login state
        user_data_dir = "./user_data"
        print(f"Launching browser with persistent context in {user_data_dir}...")
        
        context = await p.chromium.launch_persistent_context(
            user_data_dir,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        
        page = await context.new_page()
        
        print("\n1. Navigating to Zillow. Please log in with your Google account.")
        await page.goto("https://www.zillow.com")
        
        # Keep the browser open until the user closes it or we manually stop
        print("\n--- ACTION REQUIRED ---")
        print("Log in to Zillow and Redfin (open a new tab for Redfin if needed).")
        print("When you are finished and logged in, simply close the browser window or press Ctrl+C here.")
        
        try:
            # Wait indefinitely until the browser is closed
            while len(context.pages) > 0:
                await asyncio.sleep(1)
        except Exception:
            pass
        finally:
            await context.close()
            print("\nSession saved. You can now run the scraper in headless mode.")

if __name__ == "__main__":
    asyncio.run(run())
