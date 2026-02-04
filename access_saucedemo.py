from playwright.sync_api import sync_playwright

def main():
    # 使用Playwright访问Sauce Demo网站
    with sync_playwright() as p:
        # 启动浏览器（这里使用 Chromium）
        browser = p.chromium.launch(headless=False)  # 设置headless=False可以看到浏览器操作
        
        # 创建一个新的页面
        page = browser.new_page()
        
        # 访问Sauce Demo网站
        page.goto("https://www.saucedemo.com/")
        
        # 输出页面标题以确认成功访问
        print(f"页面标题: {page.title()}")
        
        # 等待几秒钟以便查看页面
        page.wait_for_timeout(50000)
        
        # 关闭浏览器
        browser.close()

if __name__ == "__main__":
    main()