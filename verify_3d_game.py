import asyncio
from playwright.async_api import async_playwright
import subprocess
import time

async def verify_3d_game():
    # Start local server
    server_process = subprocess.Popen(["python3", "-m", "http.server", "8002"], cwd="game")
    time.sleep(2)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(viewport={"width": 1024, "height": 768})
        page = await context.new_page()

        try:
            await page.goto("http://localhost:8002/v2_3d.html")
            await asyncio.sleep(2) # Wait for Three.js to init

            # 1. Base 3D View
            await page.screenshot(path="screenshot_3d_office.png")
            print("Captured 3D office screenshot.")

            # 2. Test Mask
            await page.click("id=mask-btn")
            await asyncio.sleep(0.5)
            await page.screenshot(path="screenshot_3d_mask.png")
            print("Captured 3D mask screenshot.")
            await page.click("id=mask-btn") # Off

            # 3. Test Monitor / Encryption
            await page.click("id=monitor-btn")
            await asyncio.sleep(0.5)
            await page.screenshot(path="screenshot_3d_monitor.png")
            print("Captured 3D monitor screenshot.")

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await browser.close()
            server_process.terminate()

if __name__ == "__main__":
    asyncio.run(verify_3d_game())
