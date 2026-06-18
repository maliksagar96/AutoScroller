from playwright.sync_api import sync_playwright
from collections import Counter
import csv
import time

song_counter = Counter()
TARGET_SONGS = 1000

with sync_playwright() as p:
  browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")

  context = browser.contexts[0]
  page = context.new_page()

  page.goto("https://www.youtube.com/shorts/A9qTzHY9Kxo")

  songs_found = 0

  while songs_found < TARGET_SONGS:
    song_name = None
    start = time.time()
    timeout = 4

    while time.time() - start < timeout:

      for text in page.locator("span").all_text_contents():
        text = text.strip()

        if "·" in text:
          song_name = text.split("·")[0].strip()
          break

      if song_name:
        break

      page.wait_for_timeout(200)

    if song_name:
      song_counter[song_name] += 1
      songs_found += 1

      print(f"{songs_found}: {song_name}")

    # Move to next Short		
    page.keyboard.press("ArrowDown")
    page.wait_for_timeout(2000)

  browser.close()

with open("songs.csv", "w", newline="", encoding="utf-8") as f:
  writer = csv.writer(f)

  writer.writerow(["song_name", "frequency"])

  for song, freq in song_counter.most_common():
    writer.writerow([song, freq])

print(song_counter)