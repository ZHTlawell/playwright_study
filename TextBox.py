from playwright.sync_api import sync_playwright
from playwright.sync_api import expect

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://demoqa.com/text-box",timeout=60000)
        print(page.title())
        page.wait_for_selector('form#userForm',timeout=20000)
        page.fill('input#userName', "张三")
        page.fill('input#userEmail', 'zhangsan@example.com')
        page.fill('textarea#currentAddress', '中国')
        page.fill('textarea#permanentAddress', '中国')
        page.locator('button#submit').click()
        expect(page.locator('div#output')).to_be_visible()
        page.wait_for_timeout(2000)
    pass



if __name__ == "__main__":
    main()