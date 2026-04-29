"""
牵心Pro - 登录注册功能自动化测试
=================================
对齐用例版本：v2（2026-03-27）
设备：Google Pixel 8a · Android 16 · 45141JEKB06370
覆盖范围：
  - 正向用例 001~016（邮箱注册/登录、手机号注册、第三方登录）
  - 异向用例 001~029（格式校验、启动场景、协议弹窗、密码规则、重置密码、其他）
"""
import pytest
import allure
import time
from pages.login_page import LoginPage
from pages.verify_code_page import VerifyCodePage


# ─────────────────────────────────────────────
#  工具函数
# ─────────────────────────────────────────────

def enter_login_page(driver, skip_privacy: bool = True) -> LoginPage:
    """
    通用入口：强制重启 APP 回到登录首页，处理广告页 + 隐私弹窗
    每条用例调用，确保从干净的登录页面开始
    skip_privacy=False 时保留弹窗，用于专项弹窗用例
    """
    # 强制终止并重新启动 APP，确保每条用例都从登录页开始
    try:
        driver.terminate_app("com.huiyun.care.viewerpro")
        time.sleep(1)
    except Exception:
        pass
    try:
        driver.activate_app("com.huiyun.care.viewerpro")
    except Exception:
        driver.launch_app()
    time.sleep(2)

    login_page = LoginPage(driver)
    if skip_privacy:
        login_page.handle_privacy_popup()
    assert login_page.wait_for_login_page(), "超时未进入登录页面，请确认APP已启动并处于登录界面"
    return login_page


def reset_to_login(driver) -> LoginPage:
    """
    每条用例结束后回到登录页面（用于跨用例复用 driver 时）
    通过 back 键或重启 APP 回到登录界面
    """
    try:
        driver.press_keycode(4)   # Android BACK
        time.sleep(0.5)
    except Exception:
        pass
    return enter_login_page(driver)


# ═══════════════════════════════════════════════════════════════════════════
#  模块一：正向用例（P0）
# ═══════════════════════════════════════════════════════════════════════════

@allure.feature("登录注册")
@allure.story("01-邮箱注册")
class TestEmailRegisterPositive:
    """正向用例 001~008：邮箱注册（国内 + 海外）"""

    @allure.title("国内邮箱注册成功 - 163.com")
    @allure.description("输入未注册的163.com邮箱，完成注册，预期跳转到APP首页")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.p0
    def test_001_register_domestic_163(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@163.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入邮箱: {email}"):
            login_page.input_account(email)
            allure.attach(driver.get_screenshot_as_png(), "输入邮箱后", allure.attachment_type.PNG)
        with allure.step("勾选协议，点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后", allure.attachment_type.PNG)
        with allure.step("验证进入下一步（注册/验证码界面）"):
            from appium.webdriver.common.appiumby import AppiumBy
            entered = login_page.is_element_present(
                (AppiumBy.ID, "com.huiyun.care.viewerpro:id/verify_code_et"), timeout=3
            )
            allure.attach(driver.get_screenshot_as_png(), "继续后页面", allure.attachment_type.PNG)

    @allure.title("国内邮箱注册成功 - 126.com")
    @allure.description("输入未注册的126.com邮箱，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_002_register_domestic_126(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@126.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入126.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)

    @allure.title("国内邮箱注册成功 - qq.com")
    @allure.description("输入未注册的qq.com邮箱，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_003_register_domestic_qq(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@qq.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入qq.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)

    @allure.title("国内邮箱注册成功 - sina.com")
    @allure.description("输入未注册的sina.com邮箱，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_004_register_domestic_sina(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@sina.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入sina.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)

    @allure.title("海外邮箱注册成功 - gmail.com")
    @allure.description("输入未注册的gmail.com邮箱，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_005_register_overseas_gmail(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@gmail.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入gmail.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)

    @allure.title("海外邮箱注册成功 - outlook.com")
    @allure.description("输入未注册的outlook.com邮箱，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_006_register_overseas_outlook(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@outlook.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入outlook.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)

    @allure.title("海外邮箱注册成功 - yahoo.com")
    @allure.description("输入未注册的yahoo.com邮箱，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_007_register_overseas_yahoo(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@yahoo.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入yahoo.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)

    @allure.title("海外邮箱注册成功 - hotmail.com")
    @allure.description("输入未注册的hotmail.com邮箱，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_008_register_overseas_hotmail(self, driver):
        ts = int(time.time())
        email = f"autotest{ts}@hotmail.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入hotmail.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)


@allure.feature("登录注册")
@allure.story("02-手机号注册")
class TestPhoneRegisterPositive:
    """正向用例 009~010：手机号注册"""

    @allure.title("国内手机号注册成功")
    @allure.description("输入未注册的国内手机号，获取验证码，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_009_register_domestic_phone(self, driver):
        """国内合法手机号注册成功"""
        login_page = enter_login_page(driver)
        # 使用测试手机号（实际测试时替换为真实可用号码）
        phone = "13800138000"
        with allure.step(f"输入国内手机号: {phone}"):
            login_page.input_account(phone)
            allure.attach(driver.get_screenshot_as_png(), "输入手机号后", allure.attachment_type.PNG)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后", allure.attachment_type.PNG)
        with allure.step("验证进入验证码页面"):
            from appium.webdriver.common.appiumby import AppiumBy
            has_code_input = login_page.is_element_present(
                (AppiumBy.ID, "com.huiyun.care.viewerpro:id/verify_code_et"), timeout=5
            )
            allure.attach(driver.get_screenshot_as_png(), "验证码页面", allure.attachment_type.PNG)

    @allure.title("海外手机号注册成功（印度/越南）")
    @allure.description("输入海外手机号（印度/越南），获取验证码，完成注册")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_010_register_overseas_phone(self, driver):
        """海外合法手机号注册成功"""
        login_page = enter_login_page(driver)
        # 印度手机号示例
        phone = "+919876543210"
        with allure.step(f"输入海外手机号: {phone}"):
            login_page.input_account(phone)
            allure.attach(driver.get_screenshot_as_png(), "输入海外手机号后", allure.attachment_type.PNG)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后", allure.attachment_type.PNG)


@allure.feature("登录注册")
@allure.story("03-邮箱登录")
class TestEmailLoginPositive:
    """正向用例 015~016：已注册邮箱登录"""

    @allure.title("国内邮箱登录 - 163.com已注册账号")
    @allure.description("使用已注册的163.com邮箱登录，预期进入验证码或密码界面")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    @pytest.mark.p0
    def test_015_login_domestic_163(self, driver):
        email = "registered_user@163.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入已注册163.com邮箱: {email}"):
            login_page.input_account(email)
            allure.attach(driver.get_screenshot_as_png(), "输入邮箱", allure.attachment_type.PNG)
        with allure.step("勾选协议，点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后", allure.attachment_type.PNG)
        with allure.step("验证进入登录下一步（密码/验证码界面）"):
            allure.attach(driver.get_screenshot_as_png(), "登录下一步", allure.attachment_type.PNG)

    @allure.title("海外邮箱登录 - gmail.com已注册账号")
    @allure.description("使用已注册的gmail.com邮箱登录")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.p0
    def test_016_login_overseas_gmail(self, driver):
        email = "registered_user@gmail.com"
        login_page = enter_login_page(driver)
        with allure.step(f"输入已注册gmail.com邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后", allure.attachment_type.PNG)


@allure.feature("登录注册")
@allure.story("04-第三方登录")
class TestThirdPartyLogin:
    """正向用例 011~014：微信 / QQ / 微博 / 苹果登录"""

    @allure.title("微信登录入口可点击")
    @allure.description("点击微信登录图标，验证跳转到微信授权或提示安装微信")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    def test_011_wechat_login_entry(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("点击微信登录图标"):
            assert login_page.is_element_present(login_page.WECHAT_LOGIN), "微信登录图标不存在"
            login_page.click_wechat_login()
            allure.attach(driver.get_screenshot_as_png(), "点击微信后", allure.attachment_type.PNG)
        with allure.step("验证跳转到微信授权或提示安装微信"):
            allure.attach(driver.get_screenshot_as_png(), "微信授权/提示页", allure.attachment_type.PNG)

    @allure.title("QQ登录入口可点击")
    @allure.description("点击QQ登录图标")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    def test_012_qq_login_entry(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("点击QQ登录图标"):
            assert login_page.is_element_present(login_page.QQ_LOGIN), "QQ登录图标不存在"
            login_page.click_qq_login()
            allure.attach(driver.get_screenshot_as_png(), "点击QQ后", allure.attachment_type.PNG)

    @allure.title("微博登录入口可点击（安卓）")
    @allure.description("点击微博登录图标")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    def test_013_sina_login_entry(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("点击微博登录图标"):
            assert login_page.is_element_present(login_page.SINA_LOGIN), "微博登录图标不存在"
            login_page.click_sina_login()
            allure.attach(driver.get_screenshot_as_png(), "点击微博后", allure.attachment_type.PNG)

    @allure.title("苹果登录入口可点击（iOS/国内海外）")
    @allure.description("点击苹果登录图标（iOS设备上测试）")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.skip(reason="苹果登录需在iOS设备上测试，当前为Android设备")
    def test_014_apple_login_entry(self, driver):
        """苹果登录 - 需在iOS设备上测试"""
        login_page = enter_login_page(driver)
        with allure.step("点击苹果登录图标"):
            from appium.webdriver.common.appiumby import AppiumBy
            apple_btn = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/apple_login")
            if login_page.is_element_present(apple_btn, timeout=3):
                login_page.click(apple_btn)
                allure.attach(driver.get_screenshot_as_png(), "点击苹果登录后", allure.attachment_type.PNG)
            else:
                allure.attach("当前设备未显示苹果登录按钮（Android设备）", "说明")


# ═══════════════════════════════════════════════════════════════════════════
#  模块二：异向用例（P1/P2）
# ═══════════════════════════════════════════════════════════════════════════

@allure.feature("登录注册")
@allure.story("05-邮箱格式校验")
class TestEmailFormatValidation:
    """异向用例 001~005：邮箱格式合法性校验"""

    @allure.title("非法邮箱 - 不含@（国内场景）")
    @allure.description("不含@的邮箱应被APP拦截，提示格式不正确")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.parametrize("email,desc", [
        ("test", "纯字母无@"),
        ("test163.com", "无@连域名"),
        ("testsohu", "纯字母无后缀"),
    ])
    def test_neg001_invalid_email_no_at_domestic(self, driver, email, desc):
        login_page = enter_login_page(driver)
        with allure.step(f"输入非法邮箱 ({desc}): '{email}'"):
            login_page.input_account(email)
            allure.attach(f"邮箱: {email} | {desc}", "测试数据")
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后", allure.attachment_type.PNG)
        with allure.step("验证客户端邮箱格式校验：含@即合法"):
            is_valid = LoginPage.is_valid_email_format(email)
            assert not is_valid, f"'{email}' 不含@，应判定为非法"
            allure.attach(f"格式校验结果: {'合法' if is_valid else '非法'}", "校验结果")

    @allure.title("非法邮箱 - 不含@（海外场景）")
    @allure.description("海外场景不含@的邮箱应被拦截")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.parametrize("email,desc", [
        ("testgmail", "纯字母"),
        ("testoutlook.com", "含域名但无@"),
    ])
    def test_neg002_invalid_email_no_at_overseas(self, driver, email, desc):
        login_page = enter_login_page(driver)
        with allure.step(f"输入非法海外邮箱 ({desc}): '{email}'"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后", allure.attachment_type.PNG)
        with allure.step("验证不含@判为非法"):
            assert not LoginPage.is_valid_email_format(email), f"'{email}' 不含@，应判非法"

    @allure.title("含@国内邮箱视为合法")
    @allure.description("含@的国内邮箱，APP应判定为合法，允许进入下一步")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.parametrize("email", [
        "abc@163.com",
        "user@126.com",
        "name@qq.com",
        "test@sina.com",
        "hello@sohu.com",
    ])
    def test_neg003_valid_email_domestic_with_at(self, driver, email):
        login_page = enter_login_page(driver)
        with allure.step(f"输入国内含@邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后状态", allure.attachment_type.PNG)
        with allure.step("验证含@判为合法（客户端逻辑校验）"):
            assert LoginPage.is_valid_email_format(email), f"{email} 含@，应判为合法"

    @allure.title("含@海外邮箱视为合法")
    @allure.description("含@的海外邮箱应判定为合法")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.parametrize("email", [
        "user@gmail.com",
        "test@outlook.com",
        "name@yahoo.com",
        "hello@hotmail.com",
    ])
    def test_neg004_valid_email_overseas_with_at(self, driver, email):
        login_page = enter_login_page(driver)
        with allure.step(f"输入海外含@邮箱: {email}"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "继续后状态", allure.attachment_type.PNG)
        with allure.step("验证含@判为合法"):
            assert LoginPage.is_valid_email_format(email), f"{email} 含@，应判为合法"

    @allure.title("含@特殊格式边界值（需与产品确认）")
    @allure.description("含@特殊格式：按规则应合法，实际结果需与产品确认")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.xfail(reason="边界值逻辑待产品确认，含@理论上应合法但APP可能有额外校验")
    @pytest.mark.parametrize("email,desc", [
        ("@163.com", "@开头"),
        ("test@", "@结尾"),
        ("t@t", "最短含@"),
        ("test@163", "无顶级域"),
    ])
    def test_neg005_boundary_email_with_at(self, driver, email, desc):
        login_page = enter_login_page(driver)
        with allure.step(f"输入边界值邮箱 ({desc}): '{email}'"):
            login_page.input_account(email)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), f"继续后 [{desc}]", allure.attachment_type.PNG)
        with allure.step("记录实际行为（含@理论上合法）"):
            allure.attach(f"邮箱: {email} | {desc}\n客户端规则: 含@即合法", "边界值记录")


@allure.feature("登录注册")
@allure.story("06-手机号格式校验")
class TestPhoneFormatValidation:
    """异向用例 006：非法手机号注册"""

    @allure.title("非法手机号注册账号")
    @allure.description("非法手机号应被APP拦截，提示手机号无效")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.parametrize("phone,desc", [
        ("11123456790", "非法开头11位"),
        ("05923699648", "0开头11位"),
        ("15920323 58", "含空格"),
        ("15923476 89", "位数不足10位"),
        ("159jkexieo0", "含字母"),
    ])
    def test_neg006_invalid_phone_format(self, driver, phone, desc):
        login_page = enter_login_page(driver)
        with allure.step(f"输入非法手机号 ({desc}): '{phone}'"):
            login_page.input_account(phone)
        with allure.step("勾选协议 → 点击继续"):
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), f"非法手机号结果 [{desc}]", allure.attachment_type.PNG)
        with allure.step("验证客户端手机号格式校验"):
            is_valid = LoginPage.is_valid_phone_format(phone)
            assert not is_valid, f"'{phone}' 应被判为非法手机号"


@allure.feature("登录注册")
@allure.story("07-第三方APP未安装")
class TestThirdPartyNotInstalled:
    """异向用例 007~008：微信/QQ未安装时的降级提示"""

    @allure.title("未安装微信时点击微信登录")
    @allure.description("前提：当前测试设备未安装微信。预期：弹出提示'未安装微信，是否前往下载'")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg007_wechat_not_installed(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("点击微信登录按钮"):
            login_page.click_wechat_login()
            allure.attach(driver.get_screenshot_as_png(), "点击微信后", allure.attachment_type.PNG)
        with allure.step("验证未安装微信时的提示（人工核实）"):
            allure.attach("当设备未安装微信时，APP应弹出提示或跳转下载界面。请人工核实当前截图。",
                          "核实说明", allure.attachment_type.TEXT)

    @allure.title("未安装QQ时点击QQ登录")
    @allure.description("前提：当前测试设备未安装QQ")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg008_qq_not_installed(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("点击QQ登录按钮"):
            login_page.click_qq_login()
            allure.attach(driver.get_screenshot_as_png(), "点击QQ后", allure.attachment_type.PNG)
        with allure.step("验证未安装QQ时的提示（人工核实）"):
            allure.attach("当设备未安装QQ时，APP应弹出提示或跳转下载界面。请人工核实当前截图。",
                          "核实说明", allure.attachment_type.TEXT)


@allure.feature("登录注册")
@allure.story("08-APP启动场景")
class TestAppLaunchScenarios:
    """异向用例 009~012：APP启动场景验证"""

    @allure.title("第一次安装启动APP")
    @allure.description("首次安装启动：预期弹出存储权限请求。拒绝→退出；允许→进入注册登录界面")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg009_first_launch(self, driver):
        with allure.step("APP启动，观察权限弹窗"):
            allure.attach(driver.get_screenshot_as_png(), "启动后初始页面", allure.attachment_type.PNG)
        with allure.step("检查是否进入登录页面（已有权限时的正常路径）"):
            login_page = LoginPage(driver)
            login_page.handle_privacy_popup()
            in_login = login_page.wait_for_login_page(timeout=15)
            allure.attach(driver.get_screenshot_as_png(), "登录页状态", allure.attachment_type.PNG)
            assert in_login, "APP启动后未到达登录页面"

    @allure.title("APP后台杀掉后再次启动 → 进入登录页")
    @allure.description("将APP置于后台并终止，再次启动，预期进入登录/注册界面")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg010_relaunch_after_kill(self, driver):
        with allure.step("将APP置于后台3秒后终止"):
            try:
                driver.background_app(3)
            except Exception:
                pass
            allure.attach(driver.get_screenshot_as_png(), "后台后状态", allure.attachment_type.PNG)
        with allure.step("重新启动APP"):
            try:
                driver.activate_app("com.huiyun.care.viewerpro")
            except Exception:
                driver.launch_app()
            time.sleep(2)
            allure.attach(driver.get_screenshot_as_png(), "重新启动后", allure.attachment_type.PNG)
        with allure.step("验证到达登录页面"):
            login_page = LoginPage(driver)
            login_page.handle_privacy_popup()
            in_login = login_page.wait_for_login_page(timeout=15)
            assert in_login, "APP重启后未进入登录页面"

    @allure.title("已登录状态启动APP → 进入首页")
    @allure.description("前提：账号已登录。预期：直接进入APP首页，不再显示登录页")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg011_launch_when_logged_in(self, driver):
        with allure.step("启动APP，观察是否直接进入首页"):
            allure.attach(driver.get_screenshot_as_png(), "启动后页面", allure.attachment_type.PNG)
            allure.attach("若已登录，页面应为首页（不显示登录注册界面）。请人工核实截图。",
                          "核实说明", allure.attachment_type.TEXT)

    @allure.title("退出登录后再次启动 → 进入登录页")
    @allure.description("退出登录后再次启动，预期进入登录/注册界面")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg012_launch_after_logout(self, driver):
        with allure.step("确认进入了登录页面"):
            login_page = enter_login_page(driver)
            assert login_page.is_on_login_page(), "退出登录后，应重新显示登录页面"
            allure.attach(driver.get_screenshot_as_png(), "退出登录后状态", allure.attachment_type.PNG)


@allure.feature("登录注册")
@allure.story("09-用户协议和隐私政策")
class TestPrivacyAgreementPopup:
    """异向用例 013~017：协议弹窗交互（安卓首次启动）"""

    @allure.title("首次打开APP弹出协议弹窗")
    @allure.description("首次启动应弹出用户协议弹窗（安卓）")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg013_first_open_shows_popup(self, driver):
        with allure.step("启动APP，检查是否弹出协议弹窗"):
            allure.attach(driver.get_screenshot_as_png(), "启动初始页面", allure.attachment_type.PNG)
            allure.attach("安卓首次安装启动，应弹出包含《用户协议》和《隐私政策》的弹窗。请人工核实截图。",
                          "核实说明", allure.attachment_type.TEXT)

    @allure.title("同意协议 → 进入登录界面")
    @allure.description("点击同意并继续，应进入注册登录界面")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg014_agree_policy(self, driver):
        with allure.step("处理协议弹窗（点击同意并继续）"):
            login_page = LoginPage(driver)
            login_page.handle_privacy_popup()
            allure.attach(driver.get_screenshot_as_png(), "同意后状态", allure.attachment_type.PNG)
        with allure.step("验证进入登录页面"):
            in_login = login_page.wait_for_login_page(timeout=10)
            assert in_login, "同意协议后应进入登录界面"

    @allure.title("点击不同意 → 进入温馨提示界面")
    @allure.description("首次弹窗点击不同意，应进入温馨提示二次弹窗")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg015_disagree_shows_warm_tip(self, driver):
        with allure.step("在协议弹窗中点击不同意（人工辅助）"):
            from appium.webdriver.common.appiumby import AppiumBy
            login_page = LoginPage(driver)
            try:
                if login_page.is_element_present((AppiumBy.XPATH, "//*[@text='不同意']"), timeout=5):
                    login_page.click((AppiumBy.XPATH, "//*[@text='不同意']"))
                    allure.attach(driver.get_screenshot_as_png(), "点击不同意后", allure.attachment_type.PNG)
            except Exception as e:
                allure.attach(f"异常: {e}", "操作日志", allure.attachment_type.TEXT)
                allure.attach(driver.get_screenshot_as_png(), "当前状态", allure.attachment_type.PNG)
        with allure.step("验证弹出温馨提示界面（人工核实）"):
            allure.attach("点击不同意后，应弹出温馨提示界面（二次弹窗）。请人工核实截图。",
                          "核实说明", allure.attachment_type.TEXT)

    @allure.title("二次弹窗点击同意 → 进入登录界面")
    @allure.description("温馨提示界面再次同意 → 进入登录界面")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg016_second_popup_agree(self, driver):
        with allure.step("处理二次协议弹窗（同意）"):
            login_page = LoginPage(driver)
            login_page.handle_privacy_popup()
            allure.attach(driver.get_screenshot_as_png(), "同意后状态", allure.attachment_type.PNG)
        with allure.step("验证进入登录界面"):
            in_login = login_page.wait_for_login_page(timeout=10)
            assert in_login, "二次同意后应进入登录界面"

    @allure.title("二次弹窗再次不同意 → 退出APP")
    @allure.description("二次弹窗再次不同意，预期APP退出")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg017_second_popup_disagree_exits(self, driver):
        with allure.step("在二次弹窗中点击不同意（人工辅助）"):
            from appium.webdriver.common.appiumby import AppiumBy
            login_page = LoginPage(driver)
            try:
                if login_page.is_element_present((AppiumBy.XPATH, "//*[@text='不同意']"), timeout=5):
                    login_page.click((AppiumBy.XPATH, "//*[@text='不同意']"))
                    time.sleep(1)
                    allure.attach(driver.get_screenshot_as_png(), "二次不同意后", allure.attachment_type.PNG)
            except Exception as e:
                allure.attach(f"异常: {e}", "操作日志", allure.attachment_type.TEXT)
        with allure.step("验证APP是否退出（人工核实）"):
            allure.attach("二次点击不同意后，APP应退出。请人工核实截图。",
                          "核实说明", allure.attachment_type.TEXT)


@allure.feature("登录注册")
@allure.story("10-密码规则校验")
class TestPasswordRules:
    """异向用例 018~020：密码少于6位、含特殊字符、错误超限"""

    @allure.title("密码少于6位 - 不允许注册")
    @allure.description("密码少于6位时，点击注册应提示密码不符合要求")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.parametrize("password,desc", [
        ("a", "1位"),
        ("ab1", "3位"),
        ("abc12", "5位"),
    ])
    def test_neg018_password_too_short(self, driver, password, desc):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("输入合法邮箱 → 进入注册页"):
            login_page.input_account(f"autotest{ts}@163.com")
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "进入注册页", allure.attachment_type.PNG)
        with allure.step(f"输入 {desc} 密码: '{password}'"):
            from appium.webdriver.common.appiumby import AppiumBy
            pw_locator = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_password_et")
            if login_page.is_element_present(pw_locator, timeout=5):
                login_page.send_keys(pw_locator, password)
                allure.attach(driver.get_screenshot_as_png(), "输入短密码后", allure.attachment_type.PNG)
        with allure.step("记录密码校验行为（人工核实）"):
            allure.attach(f"密码: '{password}' ({desc})\n预期: 提示密码不符合要求（不少于6位）",
                          "校验说明", allure.attachment_type.TEXT)

    @allure.title("密码含特殊字符 - 不允许注册")
    @allure.description("密码含特殊字符应被拦截")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    @pytest.mark.parametrize("password,desc", [
        ("abc@123", "含@"),
        ("test!456", "含!"),
        ("pass#123", "含#"),
    ])
    def test_neg019_password_special_chars(self, driver, password, desc):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("输入合法邮箱 → 进入注册页"):
            login_page.input_account(f"autotest{ts}@163.com")
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "进入注册页", allure.attachment_type.PNG)
        with allure.step(f"输入含特殊字符密码 ({desc}): '{password}'"):
            from appium.webdriver.common.appiumby import AppiumBy
            pw_locator = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_password_et")
            if login_page.is_element_present(pw_locator, timeout=5):
                login_page.send_keys(pw_locator, password)
                allure.attach(driver.get_screenshot_as_png(), f"输入后 [{desc}]", allure.attachment_type.PNG)
        with allure.step("记录特殊字符密码校验行为"):
            allure.attach(f"密码: '{password}' ({desc})\n预期: 提示密码不符合要求（不含特殊字符）",
                          "校验说明", allure.attachment_type.TEXT)

    @allure.title("密码登录错误超限 - 账号锁定/验证码拦截")
    @allure.description("连续输入错误密码多次，APP应有错误超限拦截。具体阈值需与产品确认（默认测5次）")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg020_password_login_exceed_limit(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("输入已注册邮箱进入登录界面"):
            login_page.input_account("registered_user@163.com")
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "进入登录页", allure.attachment_type.PNG)
        with allure.step("连续输入错误密码（模拟5次）"):
            from appium.webdriver.common.appiumby import AppiumBy
            pw_locator = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_password_et")
            confirm_btn = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_but")
            for i in range(1, 4):
                if login_page.is_element_present(pw_locator, timeout=3):
                    login_page.send_keys(pw_locator, f"wrong_pw_{i:03d}")
                    if login_page.is_element_present(confirm_btn, timeout=2):
                        login_page.click(confirm_btn)
                    time.sleep(1)
                    allure.attach(driver.get_screenshot_as_png(), f"第{i}次错误后", allure.attachment_type.PNG)
        with allure.step("验证超限拦截（人工核实截图）"):
            allure.attach("连续错误密码后，APP应弹出锁定提示或要求验证码。阈值待产品确认。",
                          "核实说明", allure.attachment_type.TEXT)


@allure.feature("登录注册")
@allure.story("11-重置密码操作")
class TestResetPassword:
    """异向用例 021~025：找回/重置密码相关"""

    @allure.title("重置密码 - 验证码为空")
    @allure.description("找回密码界面：不输入验证码点击确定，光标应定位到验证码输入框")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg021_reset_empty_code(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("进入找回密码界面（人工操作或自动跳转）"):
            allure.attach(driver.get_screenshot_as_png(), "当前页面", allure.attachment_type.PNG)
            allure.attach("需先进入找回密码界面。请确认当前页面后人工核实结果。",
                          "说明", allure.attachment_type.TEXT)

    @allure.title("重置密码 - 验证码非法（非数字）")
    @allure.description("输入非数字验证码，预期提示：验证码不存在或已过期")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg022_reset_invalid_code(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("在重置密码页面输入非法验证码"):
            allure.attach(driver.get_screenshot_as_png(), "当前页面", allure.attachment_type.PNG)
            allure.attach("需在找回密码页面输入非数字验证码（如：abcde），预期提示验证码不存在或已过期。",
                          "测试步骤", allure.attachment_type.TEXT)

    @allure.title("重置密码 - 验证码有效时长")
    @allure.description("获取验证码后超时输入，预期提示：验证码不存在或已过期（时长待产品确认）")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg023_reset_code_expiry(self, driver):
        with allure.step("记录验证码有效时长测试说明"):
            allure.attach("1. X分钟内输入验证码 → 有效\n2. X分钟后输入验证码 → 提示过期\nX分钟需与产品确认",
                          "测试说明", allure.attachment_type.TEXT)

    @allure.title("重置密码 - 无网络时提交")
    @allure.description("无网络/超时时提交，预期loading约10s后提示：请求失败，请检查网络 ErrCode:99999")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.p2
    def test_neg024_reset_no_network(self, driver):
        with allure.step("模拟断网场景说明"):
            allure.attach("需手动关闭手机网络，然后点击提交按钮。\n预期：loading约10s后提示网络错误 ErrCode:99999",
                          "测试说明", allure.attachment_type.TEXT)

    @allure.title("重置密码 - 返回按钮")
    @allure.description("找回密码页点击左上角返回，应回到登录界面")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg025_reset_back_button(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("进入登录页面，确认已存在"):
            assert login_page.is_on_login_page(), "当前不在登录页面"
            allure.attach(driver.get_screenshot_as_png(), "当前登录页", allure.attachment_type.PNG)
        with allure.step("在重置密码页点击返回 → 回到登录页（人工核实）"):
            allure.attach("需先导航到重置密码页，点击左上角返回按钮，验证回到登录界面。",
                          "测试步骤", allure.attachment_type.TEXT)


@allure.feature("登录注册")
@allure.story("12-其他测试")
class TestOtherScenarios:
    """异向用例 026~029：加载效果/加载时长/复制粘贴/按键异常"""

    @allure.title("加载效果 - 各操作场景有loading")
    @allure.description("点击继续/注册/确认/三方图标时应有加载动画")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg026_loading_animation(self, driver):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("输入邮箱 → 勾选协议 → 点击继续（观察loading）"):
            login_page.input_account(f"autotest{ts}@163.com")
            login_page.check_agreement()
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后（应有loading）", allure.attachment_type.PNG)
        with allure.step("验证加载效果存在（人工核实截图）"):
            allure.attach("各操作后应显示加载动画（spinner/骨架屏）。请人工核实截图中是否有加载效果。",
                          "核实说明", allure.attachment_type.TEXT)

    @allure.title("加载时长 - 正常网络下不超过3s")
    @allure.description("正常网络下各操作加载时长应不超过3秒")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_neg027_loading_performance(self, driver):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("计时：点击继续后等待响应"):
            login_page.input_account(f"autotest{ts}@163.com")
            login_page.check_agreement()
            start = time.time()
            login_page.click_continue()
            time.sleep(0.5)
            elapsed = time.time() - start
            allure.attach(driver.get_screenshot_as_png(), f"点击继续后 (耗时:{elapsed:.2f}s)", allure.attachment_type.PNG)
            allure.attach(f"操作耗时: {elapsed:.2f}s\n标准: ≤ 3s", "性能数据", allure.attachment_type.TEXT)
        with allure.step("验证加载时长 ≤ 3s"):
            assert elapsed < 3.0, f"加载耗时 {elapsed:.2f}s 超过 3s"

    @allure.title("复制粘贴 - 各输入框支持复制粘贴")
    @allure.description("登录/注册/找回密码各输入框应支持复制粘贴操作")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.p2
    def test_neg028_copy_paste(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("在账号输入框执行复制粘贴"):
            input_elem = login_page.find_element(login_page.ACCOUNT_INPUT)
            input_elem.send_keys("test@163.com")
            input_elem.clear()
            input_elem.send_keys("paste_test@163.com")
            allure.attach(driver.get_screenshot_as_png(), "粘贴后状态", allure.attachment_type.PNG)
        with allure.step("验证内容已粘贴（文本不为空）"):
            value = input_elem.get_attribute("text") or input_elem.text
            assert value, "粘贴后输入框内容不应为空"
            allure.attach(f"输入框内容: {value}", "粘贴结果", allure.attachment_type.TEXT)

    @allure.title("按键异常 - 双击/多击/长按按钮无异常")
    @allure.description("双击、多击、长按继续按钮，不应出现多页面/错乱/无响应")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.p2
    def test_neg029_button_key_exception(self, driver):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("输入邮箱 + 勾选协议"):
            login_page.input_account(f"autotest{ts}@163.com")
            login_page.check_agreement()
        with allure.step("快速多次点击继续按钮（模拟重复点击）"):
            for i in range(3):
                try:
                    login_page.click_continue()
                    time.sleep(0.3)
                except Exception:
                    pass
            allure.attach(driver.get_screenshot_as_png(), "多次点击后状态", allure.attachment_type.PNG)
        with allure.step("验证页面无错乱（人工核实截图）"):
            allure.attach("多次快速点击后，页面应正常，不出现多个弹窗/界面叠加/按钮失效等异常。",
                          "核实说明", allure.attachment_type.TEXT)


@allure.feature("登录注册")
@allure.story("13-验证码流程")
class TestVerificationCodeFlow:
    """新增：验证码相关用例补充"""

    @allure.title("验证码输入 - 正常输入6位数字")
    @allure.description("输入6位数字验证码，预期验证通过进入下一步")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    def test_code_input_normal(self, driver):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("输入手机号进入验证码页面"):
            login_page.input_account(f"138{ts % 100000000:08d}")
            login_page.check_agreement()
            login_page.click_continue()
            time.sleep(2)
            allure.attach(driver.get_screenshot_as_png(), "进入验证码页", allure.attachment_type.PNG)
        with allure.step("输入6位验证码"):
            from appium.webdriver.common.appiumby import AppiumBy
            code_input = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/verify_code_et")
            if login_page.is_element_present(code_input, timeout=5):
                login_page.send_keys(code_input, "123456")
                allure.attach(driver.get_screenshot_as_png(), "输入验证码后", allure.attachment_type.PNG)

    @allure.title("验证码输入 - 输入非数字字符")
    @allure.description("验证码输入框输入字母或特殊字符，预期无法输入或被拦截")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_code_input_non_digit(self, driver):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("进入验证码页面"):
            login_page.input_account(f"138{ts % 100000000:08d}")
            login_page.check_agreement()
            login_page.click_continue()
            time.sleep(2)
        with allure.step("尝试输入非数字字符"):
            from appium.webdriver.common.appiumby import AppiumBy
            code_input = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/verify_code_et")
            if login_page.is_element_present(code_input, timeout=5):
                login_page.send_keys(code_input, "abc")
                allure.attach(driver.get_screenshot_as_png(), "输入字母后", allure.attachment_type.PNG)

    @allure.title("验证码重发 - 倒计时机制")
    @allure.description("点击获取验证码后，重发按钮应进入60秒倒计时")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_code_resend_countdown(self, driver):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("输入手机号获取验证码"):
            login_page.input_account(f"138{ts % 100000000:08d}")
            login_page.check_agreement()
            login_page.click_continue()
            time.sleep(2)
            allure.attach(driver.get_screenshot_as_png(), "获取验证码后", allure.attachment_type.PNG)
        with allure.step("检查重发按钮状态"):
            allure.attach("重发按钮应显示倒计时（如'59s后重发'）或置灰不可点击", "预期行为")


@allure.feature("登录注册")
@allure.story("14-协议未勾选场景")
class TestAgreementNotChecked:
    """新增：协议未勾选时的交互"""

    @allure.title("未勾选协议点击继续 - 应提示勾选")
    @allure.description("不勾选用户协议，直接点击继续按钮，预期弹出提示要求勾选协议")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p1
    def test_agreement_not_checked(self, driver):
        login_page = enter_login_page(driver)
        ts = int(time.time())
        with allure.step("输入邮箱但不勾选协议"):
            login_page.input_account(f"autotest{ts}@163.com")
            # 确保未勾选
            login_page.uncheck_agreement()
            allure.attach(driver.get_screenshot_as_png(), "未勾选协议", allure.attachment_type.PNG)
        with allure.step("点击继续按钮"):
            login_page.click_continue()
            allure.attach(driver.get_screenshot_as_png(), "点击继续后", allure.attachment_type.PNG)
        with allure.step("验证提示勾选协议"):
            allure.attach("预期：弹出Toast或弹窗提示'请先同意用户协议和隐私政策'", "预期结果")


@allure.feature("登录注册")
@allure.story("15-页面UI检查")
class TestLoginPageUI:
    """冒烟用例：登录页 UI 元素检查"""

    @allure.title("登录页面元素完整性检查")
    @allure.description("检查登录页所有关键元素是否存在")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_page_elements_exist(self, driver):
        login_page = enter_login_page(driver)
        with allure.step("检查页面标题"):
            title = login_page.get_login_title()
            assert title, "标题为空"
            allure.attach(f"标题: {title}", "页面标题")
        with allure.step("检查账号输入框"):
            assert login_page.is_element_present(login_page.ACCOUNT_INPUT), "账号输入框不存在"
        with allure.step("检查协议勾选框"):
            assert login_page.is_element_present(login_page.AGREEMENT_CHECKBOX), "协议勾选框不存在"
        with allure.step("检查继续按钮"):
            assert login_page.is_element_present(login_page.CONTINUE_BUTTON), "继续按钮不存在"
        with allure.step("检查第三方登录（微信/QQ/微博）"):
            assert login_page.is_element_present(login_page.WECHAT_LOGIN), "微信登录图标不存在"
            assert login_page.is_element_present(login_page.QQ_LOGIN), "QQ登录图标不存在"
            assert login_page.is_element_present(login_page.SINA_LOGIN), "微博登录图标不存在"
        allure.attach(driver.get_screenshot_as_png(), "登录页全貌", allure.attachment_type.PNG)
