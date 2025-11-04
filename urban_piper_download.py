from browser_use import Browser
import asyncio, os, datetime
import argparse
import logging

# --- Setup Logging ---
log_dir = os.path.join(os.getcwd(), "logs")
if not os.path.exists(log_dir):
    os.makedirs(log_dir)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(log_dir, "urbanpiper.log")),
        logging.StreamHandler()
    ]
)

async def main(headless: bool):
  email = os.getenv("URBANPIPER_EMAIL")
  password = os.getenv("URBANPIPER_PASSWORD")
  downloads_path = os.path.join("/app", "downloads")
  screenshots_path = os.path.join("/app", "screenshots")

  if not os.path.exists(downloads_path):
      os.makedirs(downloads_path)
  if not os.path.exists(screenshots_path):
      os.makedirs(screenshots_path)

  browser = await Browser.start(headless=headless)
  page = await browser.new_page(accept_downloads=True)

  try:
    logging.info("[1] Navigating to UrbanPiper...")
    await page.goto("https://prime.urbanpiper.com/")

    logging.info("[2] Logging in...")
    await page.fill('input[type="email"]', email, timeout=15000)
    await page.fill('input[type="password"]', password, timeout=15000)
    await page.click('button:has-text("Sign In")', timeout=15000)

    await page.wait_for_selector('text=Dashboard', timeout=45000)

    logging.info("[3] Navigating to Store Reports...")
    await page.click('text=More', timeout=15000)
    await page.click('text=Store Reports', timeout=15000)

    # Download Order Transactions
    logging.info("[4] Downloading Order Transactions...")
    await page.fill('input[placeholder="Search reports"]', "Order Transactions", timeout=15000)
    await page.click('text=Order Transactions', timeout=15000)
    await page.click('button:has-text("Last 7 Days")', timeout=15000)
    async with page.expect_download() as download_info:
        await page.click('button:has-text("Download")', timeout=15000)
    download = await download_info.value
    await download.save_as(os.path.join(downloads_path, "order_transactions.csv"))
    logging.info(f"Saved Order Transactions to {os.path.join(downloads_path, 'order_transactions.csv')}")

    # Go back to reports page
    await page.click('text=Store Reports', timeout=15000)

    # Download Item Wise Order Transactions
    logging.info("[5] Downloading Item Wise Order Transactions...")
    await page.fill('input[placeholder="Search reports"]', "Item Wise Order Transactions", timeout=15000)
    await page.click('text=Item Wise Order Transactions', timeout=15000)
    await page.click('button:has-text("Last 7 Days")', timeout=15000)
    async with page.expect_download() as download_info:
        await page.click('button:has-text("Download")', timeout=15000)
    download = await download_info.value
    await download.save_as(os.path.join(downloads_path, "item_wise_order_transactions.csv"))
    logging.info(f"Saved Item Wise Order Transactions to {os.path.join(downloads_path, 'item_wise_order_transactions.csv')}")

    logging.info("[\u2714] Reports downloaded successfully!")

  except Exception as e:
    logging.error(f"An error occurred: {e}")
    screenshot_file = os.path.join(screenshots_path, f"error_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
    await page.screenshot(path=screenshot_file)
    logging.info(f"Screenshot saved to {screenshot_file}")
  finally:
    await browser.close()

if __name__ == "__main__":
  parser = argparse.ArgumentParser()
  parser.add_argument("--headless", action="store_true", help="Run browser in headless mode")
  args = parser.parse_args()
  asyncio.run(main(headless=args.headless))