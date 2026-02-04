from playwright.sync_api import sync_playwright

def main():
    # 使用Playwright访问Sauce Demo网站并登录
    with sync_playwright() as p:
        # 启动浏览器（这里使用 Chromium）
        browser = p.chromium.launch(headless=False)  # 设置headless=False可以看到浏览器操作
        
        # 创建一个新的页面
        page = browser.new_page()
        
        # 访问Sauce Demo网站
        page.goto("https://www.saucedemo.com/")
        
        # 输出页面标题以确认成功访问
        print(f"页面标题: {page.title()}")
        
        # 等待登录表单加载完成
        page.wait_for_selector('input#user-name')  # 等待用户名输入框出现
        
        # 填写用户名和密码
        # Sauce Demo提供标准测试账号：
        # 标准用户: standard_user / secret_sauce
        # 问题用户: problem_user / secret_sauce
        # 锁定用户: locked_out_user / secret_sauce
        
        page.fill('input#user-name', 'standard_user')
        page.fill('input#password', 'secret_sauce')
        
        # 点击登录按钮
        page.click('input#login-button')
        
        # 等待登录成功后的页面加载
        page.wait_for_load_state('networkidle')
        
        # 验证是否登录成功（检查是否存在产品列表）
        if page.locator('.inventory_item').count() > 0:
            print("登录成功！已进入产品页面")
        else:
            print("登录可能失败，请检查凭据")


        # 等待几秒钟以便查看页面
        page.wait_for_timeout(50000)
        
        # 关闭浏览器
        browser.close()

if __name__ == "__main__":
    main()