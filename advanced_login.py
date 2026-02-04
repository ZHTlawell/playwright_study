from playwright.sync_api import sync_playwright, TimeoutError
import time

def login_to_saucedemo(username, password, headless=True):
    """
    登录Sauce Demo网站
    
    Args:
        username: 用户名
        password: 密码
        headless: 是否无头模式
    
    Returns:
        tuple: (success, page, browser) - 登录是否成功，页面对象，浏览器对象
    """
    try:
        with sync_playwright() as p:
            # 启动浏览器
            browser = p.chromium.launch(headless=headless)
            page = browser.new_page()
            
            print(f"正在访问 https://www.saucedemo.com/")
            page.goto("https://www.saucedemo.com/")
            
            # 等待登录表单加载
            try:
                page.wait_for_selector('input#user-name', timeout=10000)
            except TimeoutError:
                print("等待登录表单超时")
                browser.close()
                return False, None, None
            
            # 填写登录信息
            print(f"填写用户名: {username}")
            page.fill('input#user-name', username)
            
            print(f"填写密码: {password}")
            page.fill('input#password', password)
            
            # 点击登录按钮
            print("点击登录按钮...")
            page.click('button#login-button')
            
            # 等待页面跳转或错误消息
            try:
                # 尝试等待产品页面加载（登录成功）
                page.wait_for_selector('.inventory_item', timeout=5000)
                print("✅ 登录成功！")
                return True, page, browser
            except TimeoutError:
                # 检查是否有错误消息（登录失败）
                try:
                    error_message = page.locator('h3[data-test="error"]').inner_text()
                    print(f"❌ 登录失败: {error_message}")
                    return False, page, browser
                except:
                    print("⚠️ 未知状态，可能是网络问题")
                    return False, page, browser
                    
    except Exception as e:
        print(f"登录过程中出现错误: {e}")
        return False, None, None

def main():
    """主函数：演示不同的登录场景"""
    
    print("=" * 50)
    print("Sauce Demo 登录测试")
    print("=" * 50)
    
    # 测试标准用户登录
    print("\n1. 测试标准用户登录:")
    success, page, browser = login_to_saucedemo('standard_user', 'secret_sauce', headless=False)
    if success and page:
        # 在产品页面进行一些操作
        print("获取产品数量:", page.locator('.inventory_item').count())
        page.wait_for_timeout(3000)
        browser.close()
    
    # 测试问题用户登录
    print("\n2. 测试问题用户登录:")
    success, page, browser = login_to_saucedemo('problem_user', 'secret_sauce', headless=False)
    if success and page:
        print("问题用户登录成功")
        page.wait_for_timeout(3000)
        browser.close()
    
    # 测试无效凭据
    print("\n3. 测试无效凭据:")
    success, page, browser = login_to_saucedemo('invalid_user', 'wrong_password', headless=False)
    if page:
        page.wait_for_timeout(3000)
        browser.close()
    
    print("\n" + "=" * 50)
    print("登录测试完成")

if __name__ == "__main__":
    main()