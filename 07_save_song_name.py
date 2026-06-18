from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")

    context = browser.contexts[0]
    page = context.new_page()

    page.goto("https://www.youtube.com/shorts/LhzdaX1PnMM")
    page.wait_for_timeout(2000)

    song_name = None

    for text in page.locator("span").all_text_contents():
        text = text.strip()

        # Music attribution format:
        # "Song Name · Artist"
        if "·" in text:
            song_name = text
            break

    if song_name:
        song_name = song_name.split('·')[0].strip()
        print("Song:", song_name)

        with open("song.txt", "w", encoding="utf-8") as f:
            f.write(song_name)

        print("Saved to song.txt")
    else:
        print("Song not found")
		


    browser.close()