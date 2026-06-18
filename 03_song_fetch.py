from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
#   browser = p.chromium.launch(headless=False)
  browser = p.firefox.launch(headless=False)
  page = browser.new_page()

  page.goto("https://www.youtube.com/shorts/pracm1xsMDo")

  time.sleep(5)

  elements = page.locator("span.ytAttributedStringHost.ytAttributedStringWhiteSpaceNoWrap")

  for i in range(elements.count()):
    try:
      text = elements.nth(i).inner_text().strip()
      if text:
        print(i, ":", text)
    except:
      pass

  input("Press Enter to exit...")