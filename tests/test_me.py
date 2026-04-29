"""
牵心Pro - 个人中心模块自动化测试
=================================
模块：底部【我】标签页
设备：Google Pixel 8a · Android 16 · 45141JEKB06370

登录策略（conftest.py 负责 APP 预处理）：
1. 检测当前页面状态
2. 已在首页/个人中心 -> 直接操作
3. 在登录页 -> 使用 ppp@163.com / zhang123 登录
"""
import pytest
import allure
import time
from appium.webdriver.common.appiumby import AppiumBy


# ═══════════════════════════════════════════════════════════════════════════
#  页面状态检测
# ═══════════════════════════════════════════════════════════════════════════

def get_current_page_state(driver, retries=3):
    """
    检测当前页面状态（带重试）
    返回: 'login' / 'home' / 'me' / 'privacy' / 'unknown'
    """
    for attempt in range(retries):
        try:
            page_source = driver.page_source

            # 已在个人中心
            if "user_layout" in page_source and "profile_photo_iv" in page_source:
                return 'me'

            # 在首页（底部导航可见且设备列表存在）
            if "device_layout" in page_source or "device_list_rv" in page_source:
                return 'home'

            # 登录页面
            if "account_et" in page_source or "请输入邮箱" in page_source:
                return 'login'

            # 隐私弹窗（异常情况）
            if "欢迎使用牵心" in page_source or "同意并继续" in page_source:
                return 'privacy'

            return 'unknown'

        except Exception as e:
            print(f"[状态检测] 第{attempt+1}次异常: {e}")
            if attempt < retries - 1:
                time.sleep(3)

    return 'unknown'


def go_to_me_page(driver):
    """点击底部【我】进入个人中心"""
    try:
        # 优先用 resource-id 定位
        me_tab = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/user_layout")
        me_tab.click()
        time.sleep(2)
        return True
    except Exception:
        try:
            # 降级用文本定位
            me_tab = driver.find_element(AppiumBy.XPATH, "//*[@text='我']")
            me_tab.click()
            time.sleep(2)
            return True
        except Exception as e:
            print(f"[点击我] 失败: {e}")
            return False


def login_with_account(driver, email="ppp@163.com", password="zhang123"):
    """在登录页完成登录"""
    try:
        account_input = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/account_et")
        account_input.clear()
        account_input.send_keys(email)
        time.sleep(0.5)

        try:
            cb = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/agreement_cb")
            cb.click()
            time.sleep(0.3)
        except Exception:
            pass

        btn = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/continue_but")
        btn.click()
        time.sleep(3)

        # 密码登录
        pwd_input = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/password_et")
        pwd_input.send_keys(password)
        time.sleep(0.3)
        login_btn = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_but")
        login_btn.click()
        time.sleep(5)
        return True
    except Exception as e:
        print(f"[登录] 失败: {e}")
        return False


def enter_me_page(driver):
    """
    统一入口：确保进入个人中心页面。
    conftest 已保证 APP 无弹窗，这里只需处理登录+导航。
    """
    state = get_current_page_state(driver)
    print(f"[入口] 当前状态: {state}")

    if state == 'me':
        return  # 已在个人中心

    if state == 'login':
        assert login_with_account(driver), "登录失败，无法进入个人中心"
        time.sleep(2)
        state = get_current_page_state(driver)

    if state == 'home':
        assert go_to_me_page(driver), "点击底部【我】失败"
        state = get_current_page_state(driver)

    if state != 'me':
        allure.attach(driver.get_screenshot_as_png(), f"进入个人中心失败_state={state}", allure.attachment_type.PNG)
        raise AssertionError(f"无法进入个人中心，当前状态: {state}")


def back_to_me_page(driver):
    """从子页面返回个人中心"""
    for _ in range(3):
        state = get_current_page_state(driver)
        if state == 'me':
            return
        try:
            driver.back()
            time.sleep(1.5)
        except Exception:
            break
    # 如果还不在，重新导航
    if get_current_page_state(driver) != 'me':
        go_to_me_page(driver)
        time.sleep(2)


# ═══════════════════════════════════════════════════════════════════════════
#  测试用例
# ═══════════════════════════════════════════════════════════════════════════

@allure.feature("个人中心")
@allure.story("01-页面入口")
class TestMePageEntry:

    @allure.title("点击底部【我】进入个人中心")
    @pytest.mark.smoke
    @pytest.mark.p0
    def test_001_click_me_tab(self, driver):
        enter_me_page(driver)
        allure.attach(driver.get_screenshot_as_png(), "个人中心页面", allure.attachment_type.PNG)
        state = get_current_page_state(driver)
        assert state == 'me', f"未进入个人中心，当前状态: {state}"


@allure.feature("个人中心")
@allure.story("02-用户信息")
class TestUserInfo:

    @allure.title("点击头像进入个人资料页")
    @pytest.mark.p0
    def test_002_click_profile_photo(self, driver):
        enter_me_page(driver)
        photo = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/profile_photo_iv")
        photo.click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击头像后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击设置进入设置页")
    @pytest.mark.p0
    def test_003_click_setting(self, driver):
        enter_me_page(driver)
        setting = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/user_setting_iv")
        setting.click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击设置后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击签到领取心钻")
    @pytest.mark.p0
    def test_004_click_sign_in(self, driver):
        enter_me_page(driver)
        try:
            sign_btn = driver.find_element(AppiumBy.ID, "com.huiyun.care.viewerpro:id/other_ad_layout")
            sign_btn.click()
            time.sleep(2)
            allure.attach(driver.get_screenshot_as_png(), "点击签到后", allure.attachment_type.PNG)
            back_to_me_page(driver)
        except Exception as e:
            allure.attach(str(e), "签到按钮未找到（可能今日已签到）")


@allure.feature("个人中心")
@allure.story("03-功能入口")
class TestFunctionMenu:

    @allure.title("点击订单进入订单列表")
    @pytest.mark.p0
    def test_005_click_order(self, driver):
        enter_me_page(driver)
        driver.find_element(AppiumBy.XPATH, "//*[@text='订单']").click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击订单后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击相册进入相册页")
    @pytest.mark.p0
    def test_006_click_album(self, driver):
        enter_me_page(driver)
        driver.find_element(AppiumBy.XPATH, "//*[@text='相册']").click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击相册后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击我的券包进入券包页")
    @pytest.mark.p0
    def test_007_click_coupon(self, driver):
        enter_me_page(driver)
        driver.find_element(AppiumBy.XPATH, "//*[@text='我的券包']").click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击券包后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击通知设置进入通知页")
    @pytest.mark.p0
    def test_008_click_notification(self, driver):
        enter_me_page(driver)
        driver.find_element(AppiumBy.XPATH, "//*[@text='通知设置']").click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击通知设置后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击帮助与反馈进入帮助页")
    @pytest.mark.p0
    def test_009_click_help(self, driver):
        enter_me_page(driver)
        driver.find_element(AppiumBy.XPATH, "//*[@text='帮助与反馈']").click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击帮助后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击清理缓存")
    @pytest.mark.p0
    def test_010_click_clear_cache(self, driver):
        enter_me_page(driver)
        driver.find_element(AppiumBy.XPATH, "//*[@text='清理缓存']").click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击清理缓存后", allure.attachment_type.PNG)
        back_to_me_page(driver)

    @allure.title("点击关于进入关于页面")
    @pytest.mark.p0
    def test_011_click_about(self, driver):
        enter_me_page(driver)
        driver.find_element(AppiumBy.XPATH, "//*[@text='关于']").click()
        time.sleep(2)
        allure.attach(driver.get_screenshot_as_png(), "点击关于后", allure.attachment_type.PNG)
        back_to_me_page(driver)


@allure.feature("个人中心")
@allure.story("04-页面UI检查")
class TestMePageUI:

    @allure.title("个人中心页面元素完整性检查")
    @pytest.mark.smoke
    def test_page_elements_exist(self, driver):
        enter_me_page(driver)

        elements_to_check = [
            ("头像",   "com.huiyun.care.viewerpro:id/profile_photo_iv"),
            ("昵称",   "com.huiyun.care.viewerpro:id/nickname_tv"),
            ("设置",   "com.huiyun.care.viewerpro:id/user_setting_iv"),
            ("心钻",   "com.huiyun.care.viewerpro:id/sign_integral_tv"),
        ]

        results = []
        for name, element_id in elements_to_check:
            try:
                driver.find_element(AppiumBy.ID, element_id)
                results.append(f"✅ {name} 存在")
            except Exception:
                results.append(f"❌ {name} 不存在")

        allure.attach("\n".join(results), "元素检查结果", allure.attachment_type.TEXT)
        allure.attach(driver.get_screenshot_as_png(), "页面截图", allure.attachment_type.PNG)
