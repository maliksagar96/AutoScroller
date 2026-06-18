from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
  browser = p.chromium.launch(headless=False)
  page = browser.new_page()

  page.goto("https://www.youtube.com/shorts/pKwY567rfDs")

  time.sleep(5)

  print(page.title())

  input()