from playwright.sync_api import sync_playwright

def login_and_get_page():
    """登录并返回页面对象"""
    browser = None
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            
            # 登录
            page.goto("https://www.saucedemo.com/")
            page.fill('input#user-name', 'standard_user')
            page.fill('input#password', 'secret_sauce')
            page.click('button#login-button')
            
            # 等待产品页面加载
            page.wait_for_selector('.inventory_item', timeout=10000)
            
            return page, browser
    except Exception as e:
        if browser:
            browser.close()
        raise e

def add_to_cart_by_index(index):
    """
    通过索引添加产品到购物车（从0开始）
    
    Args:
        index: 产品索引（0-5，Sauce Demo有6个产品）
    
    Returns:
        tuple: (success, cart_count)
    """
    page, browser = None, None
    try:
        page, browser = login_and_get_page()
        
        # 获取所有"Add to cart"按钮
        add_buttons = page.locator('button:text("Add to cart")')
        total_products = add_buttons.count()
        
        if index >= total_products:
            print(f"索引 {index} 超出范围，总共有 {total_products} 个产品")
            return False, 0
        
        # 获取当前购物车数量
        cart_badge = page.locator('.shopping_cart_badge')
        initial_count = int(cart_badge.inner_text()) if cart_badge.count() > 0 else 0
        
        # 点击指定索引的产品
        add_buttons.nth(index).click()
        print(f"已添加第 {index + 1} 个产品到购物车")
        
        # 等待购物车更新
        page.wait_for_timeout(1000)
        
        # 获取新的购物车数量
        new_count = int(cart_badge.inner_text()) if cart_badge.count() > 0 else 0
        
        return True, new_count
        
    finally:
        if browser:
            browser.close()

def add_multiple_products(product_indices):
    """批量添加多个产品到购物车"""
    page, browser = None, None
    try:
        page, browser = login_and_get_page()
        
        cart_badge = page.locator('.shopping_cart_badge')
        initial_count = int(cart_badge.inner_text()) if cart_badge.count() > 0 else 0
        
        for index in product_indices:
            add_buttons = page.locator('button:text("Add to cart")')
            if index < add_buttons.count():
                add_buttons.nth(index).click()
                print(f"添加产品 {index + 1}")
                page.wait_for_timeout(500)
        
        # 获取最终购物车数量
        final_count = int(cart_badge.inner_text()) if cart_badge.count() > 0 else 0
        
        return {
            'initial_count': initial_count,
            'final_count': final_count,
            'added_count': final_count - initial_count,
            'products_added': len(product_indices)
        }
        
    finally:
        if browser:
            browser.close()

def main():
    """演示各种购物车操作"""
    
    print("=== Sauce Demo 购物车操作演示 ===\n")
    
    # 方法1: 添加单个产品（第一个产品）
    print("1. 添加第一个产品:")
    success, count = add_to_cart_by_index(0)
    print(f"   结果: {'成功' if success else '失败'}, 购物车数量: {count}\n")
    
    # 方法2: 批量添加多个产品
    print("2. 批量添加产品 (索引 0, 2, 4):")
    result = add_multiple_products([0, 2, 4])
    print(f"   初始数量: {result['initial_count']}")
    print(f"   最终数量: {result['final_count']}")
    print(f"   添加数量: {result['added_count']}\n")
    
    # 方法3: 添加所有产品
    print("3. 添加所有产品:")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            
            page.goto("https://www.saucedemo.com/")
            page.fill('input#user-name', 'standard_user')
            page.fill('input#password', 'secret_sauce')
            page.click('button#login-button')
            
            page.wait_for_selector('.inventory_item', timeout=10000)
            
            # 获取所有产品数量
            products = page.locator('.inventory_item')
            total_products = products.count()
            print(f"   总产品数: {total_products}")
            
            # 添加所有产品
            add_buttons = page.locator('button:text("Add to cart")')
            for i in range(total_products):
                add_buttons.nth(i).click()
                print(f"   添加产品 {i + 1}/{total_products}")
                page.wait_for_timeout(300)
            
            # 查看最终购物车
            cart_count = int(page.locator('.shopping_cart_badge').inner_text())
            print(f"   最终购物车数量: {cart_count}")
            
            browser.close()
            
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    main()