from playwright.sync_api import sync_playwright
from playwright.sync_api import expect

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://demoqa.com/checkbox",timeout=60000)
        print(page.title())
        page.wait_for_selector('span.rct-title')
        page.locator("button.rct-option-expand-all").click()
        page.wait_for_timeout(2000)
        page.locator("button.rct-option-collapse-all").click()
        page.wait_for_timeout(2000)

    pass


if __name__ == "__main__":
    main()