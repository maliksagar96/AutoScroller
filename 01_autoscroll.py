from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
  browser = p.chromium.launch(headless=False)
  page = browser.new_page()
  page.goto("https://www.youtube.com/shorts/fJw33GyM8FM")

  time.sleep(10) # let page load

  page.mouse.click(500, 500)

  while True:
    time.sleep(1)
    page.keyboard.press("ArrowDown")