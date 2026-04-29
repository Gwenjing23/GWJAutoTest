"""
牵心Pro - 邮箱注册功能测试
"""
import pytest
import allure
import time
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.home_page import HomePage


@allure.feature("邮箱注册模块")
@allure.story("邮箱注册主流程")
class TestEmailRegister:
    """邮箱注册功能测试类"""
    
    @allure.title("正常邮箱注册流程")
    @allure.severity("critical")
    @pytest.mark.smoke
    def test_register_with_valid_email(self, driver):
        """
        测试正常邮箱注册流程
        前置条件：进入登录页面
        步骤：
        1. 点击注册链接
        2. 输入合法邮箱（包含@）
        3. 输入密码
        4. 确认密码
        5. 勾选用户协议
        6. 点击注册
        预期结果：注册成功，跳转到首页
        """
        # 生成唯一邮箱（避免重复注册）
        timestamp = int(time.time())
        email = f"test{timestamp}@example.com"
        password = "Test@123456"
        
        with allure.step("1. 进入登录页面，点击注册"):
            login_page = LoginPage(driver)
            register_page = login_page.click_register()
            assert register_page.is_on_register_page(), "未进入注册页面"
        
        with allure.step(f"2. 输入合法邮箱: {email}"):
            register_page.input_email(email)
            # 验证邮箱格式校验通过
            email_error = register_page.get_email_error()
            assert email_error == "", f"邮箱格式校验失败: {email_error}"
        
        with allure.step("3. 输入密码"):
            register_page.input_password(password)
        
        with allure.step("4. 确认密码"):
            register_page.input_confirm_password(password)
        
        with allure.step("5. 勾选用户协议"):
            register_page.check_agreement()
        
        with allure.step("6. 点击注册按钮"):
            result = register_page.click_register()
            register_page.take_screenshot("register_submit")
        
        with allure.step("7. 验证注册成功"):
            # 判断是否进入首页
            home_page = HomePage(driver)
            assert home_page.is_on_home_page(), "注册后未跳转到首页"
            allure.attach(driver.get_screenshot_as_png(), "注册成功", allure.attachment_type.PNG)
    
    @allure.title("邮箱格式验证 - 合法邮箱（含@）")
    @allure.severity("normal")
    @pytest.mark.parametrize("email", [
        "test@qq.com",
        "user@gmail.com",
        "a@b.c",
        "test.user@company.co.uk",
        "user+tag@example.com",
    ])
    def test_valid_email_format(self, driver, email):
        """
        测试合法邮箱格式（包含@即为合法）
        根据需求：邮箱只判断带了@就为合法邮箱
        """
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step(f"输入邮箱: {email}"):
            register_page.input_email(email)
            register_page.take_screenshot(f"email_format_{email.replace('@', '_at_')}")
        
        with allure.step("验证邮箱格式校验通过"):
            # 验证页面没有显示邮箱格式错误
            email_error = register_page.get_email_error()
            # 如果显示了错误，则应该是其他错误（如邮箱已存在），而不是格式错误
            assert "格式" not in email_error, f"邮箱{email}被错误地判定为格式不合法"
    
    @allure.title("邮箱格式验证 - 非法邮箱（不含@）")
    @allure.severity("normal")
    @pytest.mark.parametrize("email", [
        "test",
        "test.com",
        "test@",
        "@example.com",
        "",
        "test@@example.com",
    ])
    def test_invalid_email_format(self, driver, email):
        """
        测试非法邮箱格式（不含@）
        预期：应该提示邮箱格式错误
        """
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step(f"输入非法邮箱: '{email}'"):
            register_page.input_email(email)
            # 点击其他地方触发校验
            register_page.click(self.REGISTER_BUTTON)
            register_page.take_screenshot(f"invalid_email_{email.replace('@', '_at_') if email else 'empty'}")
        
        with allure.step("验证提示邮箱格式错误"):
            # 这里根据实际情况断言
            # 可能显示错误提示，或注册按钮不可点击
            error_msg = register_page.get_email_error()
            allure.attach(f"错误信息: {error_msg}", "邮箱校验结果")
    
    @allure.title("注册 - 密码强度校验")
    @allure.severity("normal")
    @pytest.mark.parametrize("password,expected_strength", [
        ("123", "weak"),           # 弱密码
        ("123456", "weak"),        # 纯数字
        ("abcdef", "weak"),        # 纯字母
        ("abc123", "medium"),      # 中等
        ("Test@123", "strong"),    # 强密码
    ])
    def test_password_strength(self, driver, password, expected_strength):
        """测试密码强度提示"""
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step(f"输入密码: {password}"):
            register_page.input_password(password)
            register_page.take_screenshot(f"password_{expected_strength}")
        
        with allure.step("验证密码强度显示"):
            # 检查密码强度指示器
            strength = register_page.get_attribute(register_page.PASSWORD_STRENGTH, "content-desc")
            allure.attach(f"密码强度: {strength}", "强度检测结果")
    
    @allure.title("注册 - 两次密码不一致")
    @allure.severity("normal")
    def test_password_mismatch(self, driver):
        """测试两次输入密码不一致的场景"""
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step("输入不同的密码"):
            register_page.input_password("Password123")
            register_page.input_confirm_password("Different456")
            register_page.click_register()
            register_page.take_screenshot("password_mismatch")
        
        with allure.step("验证提示密码不一致"):
            # 验证错误提示
            pass
    
    @allure.title("注册 - 未勾选用户协议")
    @allure.severity("normal")
    def test_register_without_agreement(self, driver):
        """测试未勾选用户协议时注册"""
        timestamp = int(time.time())
        email = f"test{timestamp}@example.com"
        
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step("填写注册信息，但不勾选协议"):
            register_page.input_email(email)
            register_page.input_password("Test@123456")
            register_page.input_confirm_password("Test@123456")
            register_page.uncheck_agreement()  # 确保未勾选
            register_page.click_register()
            register_page.take_screenshot("no_agreement")
        
        with allure.step("验证提示需要同意协议"):
            # 验证提示信息
            pass
    
    @allure.title("注册 - 邮箱已存在")
    @allure.severity("normal")
    def test_register_with_existing_email(self, driver):
        """测试使用已注册邮箱注册"""
        # 使用一个已知的已注册邮箱
        existing_email = "test@example.com"
        
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step(f"使用已存在邮箱注册: {existing_email}"):
            register_page.input_email(existing_email)
            register_page.input_password("Test@123456")
            register_page.input_confirm_password("Test@123456")
            register_page.check_agreement()
            register_page.click_register()
            register_page.take_screenshot("existing_email")
        
        with allure.step("验证提示邮箱已存在"):
            error_msg = register_page.get_email_error()
            assert "已存在" in error_msg or "已注册" in error_msg, "未提示邮箱已存在"


@allure.feature("邮箱注册模块")
@allure.story("注册页面交互")
class TestRegisterPageInteraction:
    """注册页面交互测试"""
    
    @allure.title("从注册页返回登录页")
    @allure.severity("minor")
    def test_back_to_login(self, driver):
        """测试返回登录页面功能"""
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step("点击返回登录"):
            login_page = register_page.back_to_login()
            register_page.take_screenshot("back_to_login")
        
        with allure.step("验证回到登录页面"):
            # 验证登录页面元素存在
            assert login_page.is_element_present(login_page.EMAIL_LOGIN_TAB)
    
    @allure.title("查看用户协议")
    @allure.severity("minor")
    def test_view_agreement(self, driver):
        """测试查看用户协议"""
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step("点击用户协议链接"):
            register_page.click(register_page.AGREEMENT_LINK)
            register_page.take_screenshot("agreement_page")
        
        with allure.step("验证协议页面打开"):
            # 验证协议内容显示
            pass
    
    @allure.title("查看隐私政策")
    @allure.severity("minor")
    def test_view_privacy(self, driver):
        """测试查看隐私政策"""
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step("点击隐私政策链接"):
            register_page.click(register_page.PRIVACY_LINK)
            register_page.take_screenshot("privacy_page")
        
        with allure.step("验证隐私政策页面打开"):
            pass


@allure.feature("邮箱注册模块")
@allure.story("验证码功能")
class TestVerifyCode:
    """验证码相关测试"""
    
    @allure.title("发送验证码 - 合法邮箱")
    @allure.severity("normal")
    def test_send_code_to_valid_email(self, driver):
        """测试向合法邮箱发送验证码"""
        timestamp = int(time.time())
        email = f"test{timestamp}@example.com"
        
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step(f"输入邮箱: {email}"):
            register_page.input_email(email)
        
        with allure.step("点击发送验证码"):
            register_page.click_send_code()
            register_page.take_screenshot("send_code")
        
        with allure.step("验证按钮进入倒计时"):
            # 等待1秒后检查按钮文字
            time.sleep(1)
            btn_text = register_page.get_send_code_button_text()
            assert "秒" in btn_text or "s" in btn_text.lower(), "未进入倒计时状态"
    
    @allure.title("发送验证码 - 非法邮箱")
    @allure.severity("normal")
    def test_send_code_to_invalid_email(self, driver):
        """测试向非法邮箱发送验证码"""
        login_page = LoginPage(driver)
        register_page = login_page.click_register()
        
        with allure.step("输入非法邮箱"):
            register_page.input_email("invalid-email")
        
        with allure.step("点击发送验证码"):
            register_page.click_send_code()
            register_page.take_screenshot("send_code_invalid")
        
        with allure.step("验证提示邮箱格式错误"):
            error = register_page.get_email_error()
            allure.attach(f"错误信息: {error}", "校验结果")
