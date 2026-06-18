from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")

    context = browser.contexts[0]
    page = context.new_page()

    page.goto("https://www.youtube.com/shorts/OcK2nvtH2Uk")
    page.wait_for_timeout(5000)

    print("\n=== TITLE ===")
    print(page.title())

    print("\n=== META TAGS ===")
    metas = page.locator("meta").evaluate_all("""
        elements => elements.map(e => ({
            name: e.getAttribute('name'),
            property: e.getAttribute('property'),
            content: e.getAttribute('content')
        }))
    """)
    print(json.dumps(metas, indent=2))

    print("\n=== ALL SPANS WITH TEXT ===")
    spans = page.locator("span").all_text_contents()

    for text in spans:
        text = text.strip()
        if text:
            print(text)

    browser.close()