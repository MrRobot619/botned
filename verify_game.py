import asyncio
from playwright.async_api import async_playwright
import os
import subprocess
import time

async def verify_game():
    # Start local server
    server_process = subprocess.Popen(["python3", "-m", "http.server", "8000"], cwd="game")
    time.sleep(2)  # Give server time to start

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={"width": 1024, "height": 768})
        page = await context.new_page()

        try:
            # 1. Main Menu
            await page.goto("http://localhost:8000")
            await page.screenshot(path="screenshot_menu.png")
            print("Captured menu screenshot.")

            # 2. Start Game
            await page.click("text=НАЧАТЬ СМЕНУ")
            await asyncio.sleep(1)
            await page.screenshot(path="screenshot_office.png")
            print("Captured office screenshot.")

            # 3. Open Monitor
            await page.click("text=MONITOR")
            await asyncio.sleep(1)
            await page.screenshot(path="screenshot_monitor.png")
            print("Captured monitor screenshot.")

            # 4. Switch Camera
            await page.click("text=CAM 03")
            await asyncio.sleep(1)
            await page.screenshot(path="screenshot_camera3.png")
            print("Captured camera 3 screenshot.")

            # 5. Close Monitor and Close Door
            await page.click("text=CLOSE MONITOR")
            await page.click("text=DOOR L")
            await asyncio.sleep(1)
            await page.screenshot(path="screenshot_door_closed.png")
            print("Captured door closed screenshot.")

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await browser.close()
            server_process.terminate()

if __name__ == "__main__":
    asyncio.run(verify_game())
