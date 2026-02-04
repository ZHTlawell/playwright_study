from playwright.sync_api import sync_playwright
from playwright.sync_api import expect

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://demoqa.com/automation-practice-form",timeout=60000)
        page.evaluate("""
        () => {
          // 删除常见广告容器
          ['#fixedban', '.ads', '.ad-banner', '.advertisement'].forEach(sel => {
            document.querySelector(sel)?.remove();
          });

          // 删除广告 iframe
          document.querySelectorAll('iframe').forEach(f => {
            if (f.src && /ad|google|doubleclick|googlesyndication/.test(f.src)) {
              f.remove();
            }
          });
        }
        """)
        print(page.title())
        page.wait_for_selector('input#userEmail',timeout=20000)
        page.fill('input#firstName',"张三")
        page.fill('input#lastName', '李')
        page.fill('input#userEmail', 'zhangsan@example.com')
        page.locator("label[for='gender-radio-1']").click()
        # page.wait_for_timeout(5000)
        # page.locator("label[for='gender-radio-2']").click()
        # page.wait_for_timeout(5000)
        # page.locator("label[for='gender-radio-3']").click()
        # page.wait_for_timeout(5000)
        page.fill('input#userNumber', '1234567890')
        dob = page.locator('input#dateOfBirthInput')
        dob.click()
        dob.fill("01/01/2000")
        page.wait_for_timeout(5000)
        # page.keyboard.press("Esc")
        # box = page.locator("div.subjects-auto-complete__control")
        # box.click()
        # page.keyboard.type("kaj;nakvns mnkv;nalm czm,.x vajwn vmcmxz m vdnmas.dfmflkwqemklmf;klac")
        # page.keyboard.press("Enter")
        # 点击控件
        page.locator("div.subjects-auto-complete__control").click()

        # 找内部 input（常见写法）
        inp = page.locator("div.subjects-auto-complete__input input")
        inp.fill("物理")
        page.keyboard.press("Tab")
        page.wait_for_timeout(5000)
        page.locator("label[for='hobbies-checkbox-1']").click()
        page.locator("label[for='hobbies-checkbox-2']").click()
        page.locator("label[for='hobbies-checkbox-3']").click()
        page.wait_for_timeout(2000)
        # 单文件上传
        page.set_input_files('input#uploadPicture','/Users/macmini/Desktop/study_playwright/data/20251216-134926.jpg')
        page.wait_for_timeout(2000)
        expect(page.locator('input#uploadPicture')).to_have_value(r"C:\fakepath\20251216-134926.jpg")
        # expect(page.get_by_text('20251216-134926.jpg')).to_be_visible()
        # 多文件上传
        # page.set_input_files('input#uploadPicture',['/Users/macmini/Desktop/study_playwright/data/20251216-134926.jpg','/Users/macmini/Desktop/study_playwright/data/飞书20260108-100523.mp4'])
        page.fill('textarea#currentAddress','你好啊大兄弟')
        page.wait_for_timeout(2000)
        expect(page.locator('textarea#currentAddress')).to_have_value('你好啊大兄弟')
        state = page.locator('div#state')
        state.click()
        page.keyboard.type("NCR")
        page.keyboard.press("Tab")

        city = page.locator('div#city')
        city.click()
        page.keyboard.type("Delhi")
        page.keyboard.press("Tab")

        page.wait_for_timeout(2000)
        page.locator("button#submit").click()
        page.wait_for_timeout(2000)
        model = page.locator("div[role='dialog']")
        expect(model).to_be_visible()
        model.locator('button#closeLargeModal').click()
        expect(model).to_be_hidden()
        page.wait_for_timeout(2000)
        browser.close()
#
#
#



# from playwright.sync_api import sync_playwright
# from playwright.sync_api import expect
#
# def main():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page= browser.new_page()
#         page.goto("https://demoqa.com/modal-dialogs",timeout=60000)
#         print(page.title())
#         page.wait_for_selector('button#showSmallModal',timeout=20000)
#         page.locator("button#showSmallModal").click()
#         modal= page.locator("div[role='dialog']")
#         modal.locator("button#closeSmallModal").click()
#         page.wait_for_timeout(2000)
#         page.locator("button#showLargeModal").click()
#         modal= page.locator("div[role='dialog']")
#         expect(modal).to_be_visible()
#         modal.locator("button#closeLargeModal").click()
#         expect(modal).to_be_hidden()
#         page.wait_for_timeout(5000)
if __name__ == "__main__":
    main()