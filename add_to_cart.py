from playwright.sync_api import sync_playwright, TimeoutError

def add_product_to_cart(product_name, headless=True):
    """
    将指定产品添加到购物车
    
    Args:
        product_name: 产品名称（用于定位）
        headless: 是否无头模式
    
    Returns:
        dict: 包含操作结果的信息
    """
    result = {
        'success': False,
        'product_name': product_name,
        'cart_count': 0,
        'error': None
    }
    
    try:
        with sync_playwright() as p:
            # 启动浏览器
            browser = p.chromium.launch(headless=headless)
            page = browser.new_page()
            
            # 访问登录页面
            print(f"访问 Sauce Demo 登录页...")
            page.goto("https://www.saucedemo.com/")
            
            # 登录（使用标准用户）
            page.fill('input#user-name', 'standard_user')
            page.fill('input#password', 'secret_sauce')
            page.click('button#login-button')
            
            # 等待产品页面加载
            try:
                page.wait_for_selector('.inventory_item', timeout=10000)
                print("产品页面加载完成")
            except TimeoutError:
                result['error'] = "产品页面加载超时"
                return result
            
            # 获取当前购物车数量
            cart_badge = page.locator('.shopping_cart_badge')
            initial_cart_count = int(cart_badge.inner_text()) if cart_badge.count() > 0 else 0
            print(f"初始购物车数量: {initial_cart_count}")
            
            # 查找并点击指定产品的"Add to cart"按钮
            # 使用产品名称进行定位
            try:
                # 方法1: 通过产品名称定位
                product_locator = page.locator(f'text="{product_name}"').first
                if product_locator.count() == 0:
                    # 方法2: 通过包含产品名称的文本定位
                    product_locator = page.locator(f'text="{product_name}"').nth(0)
                
                # 找到该产品对应的"Add to cart"按钮
                add_to_cart_button = product_locator.locator('..').locator('button:text("Add to cart")').first
                
                if add_to_cart_button.count() == 0:
                    # 备用方法：查找所有"Add to cart"按钮并尝试匹配
                    all_add_buttons = page.locator('button:text("Add to cart")')
                    for i in range(all_add_buttons.count()):
                        button = all_add_buttons.nth(i)
                        # 检查按钮是否在目标产品附近
                        parent = button.locator('..').locator('..')  # 向上两层
                        if parent.locator(f'text="{product_name}"').count() > 0:
                            add_to_cart_button = button
                            break
                
                if add_to_cart_button.count() > 0:
                    print(f"找到产品 '{product_name}' 的添加到购物车按钮")
                    add_to_cart_button.click()
                    print(f"已点击 '{product_name}' 的添加到购物车按钮")
                    
                    # 等待购物车数量更新
                    page.wait_for_timeout(1000)
                    
                    # 获取新的购物车数量
                    new_cart_count = int(cart_badge.inner_text()) if cart_badge.count() > 0 else 0
                    print(f"购物车数量更新为: {new_cart_count}")
                    
                    result['success'] = True
                    result['cart_count'] = new_cart_count
                    result['initial_cart_count'] = initial_cart_count
                    
                else:
                    result['error'] = f"未找到产品 '{product_name}' 的'Add to cart'按钮"
                    
            except Exception as e:
                result['error'] = f"添加购物车时出错: {str(e)}"
                print(f"错误: {e}")
            
            browser.close()
            
    except Exception as e:
        result['error'] = f"浏览器操作出错: {str(e)}"
    
    return result

def main():
    """主函数：演示添加购物车功能"""
    
    print("=" * 60)
    print("Sauce Demo 添加购物车功能测试")
    print("=" * 60)
    
    # 测试不同的产品
    products_to_test = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Fleece Jacket"
    ]
    
    for product in products_to_test:
        print(f"\n测试产品: {product}")
        result = add_product_to_cart(product, headless=False)
        
        if result['success']:
            print(f"✅ 成功添加 '{result['product_name']}' 到购物车")
            print(f"   购物车数量: {result['initial_cart_count']} → {result['cart_count']}")
        else:
            print(f"❌ 添加失败: {result['error']}")
    
    print("\n" + "=" * 60)
    print("添加购物车测试完成")

if __name__ == "__main__":
    main()