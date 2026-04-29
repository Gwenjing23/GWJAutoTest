"""
牵心Pro - 邮箱注册页面
"""
import re
import allure
from appium.webdriver.common.appiumby import AppiumBy
from utils.base_page import BasePage


class RegisterPage(BasePage):
    """邮箱注册页面"""
    
    # ===== 页面元素定位 =====
    
    # 页面标题
    PAGE_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@text='注册']")
    
    # 注册表单
    EMAIL_INPUT = (AppiumBy.ID, "com.qianxin.pro:id/et_register_email")
    PASSWORD_INPUT = (AppiumBy.ID, "com.qianxin.pro:id/et_register_password")
    CONFIRM_PASSWORD_INPUT = (AppiumBy.ID, "com.qianxin.pro:id/et_confirm_password")
    
    # 验证码相关
    VERIFY_CODE_INPUT = (AppiumBy.ID, "com.qianxin.pro:id/et_verify_code")
    SEND_CODE_BUTTON = (AppiumBy.ID, "com.qianxin.pro:id/btn_send_code")
    
    # 协议勾选
    AGREEMENT_CHECKBOX = (AppiumBy.ID, "com.qianxin.pro:id/cb_agreement")
    AGREEMENT_LINK = (AppiumBy.ID, "com.qianxin.pro:id/tv_agreement")
    PRIVACY_LINK = (AppiumBy.ID, "com.qianxin.pro:id/tv_privacy")
    
    # 注册按钮
    REGISTER_BUTTON = (AppiumBy.ID, "com.qianxin.pro:id/btn_register")
    
    # 返回登录
    BACK_TO_LOGIN = (AppiumBy.ID, "com.qianxin.pro:id/tv_back_to_login")
    
    # 错误提示
    EMAIL_ERROR = (AppiumBy.ID, "com.qianxin.pro:id/tv_email_error")
    PASSWORD_ERROR = (AppiumBy.ID, "com.qianxin.pro:id/tv_password_error")
    CODE_ERROR = (AppiumBy.ID, "com.qianxin.pro:id/tv_code_error")
    
    # 密码强度提示
    PASSWORD_STRENGTH = (AppiumBy.ID, "com.qianxin.pro:id/pv_password_strength")
    
    @allure.step("输入注册邮箱: {email}")
    def input_email(self, email: str):
        """输入邮箱地址"""
        self.send_keys(self.EMAIL_INPUT, email)
        return self
    
    @allure.step("输入密码")
    def input_password(self, password: str):
        """输入密码"""
        self.send_keys(self.PASSWORD_INPUT, password)
        return self
    
    @allure.step("确认密码")
    def input_confirm_password(self, password: str):
        """输入确认密码"""
        self.send_keys(self.CONFIRM_PASSWORD_INPUT, password)
        return self
    
    @allure.step("输入验证码: {code}")
    def input_verify_code(self, code: str):
        """输入验证码"""
        self.send_keys(self.VERIFY_CODE_INPUT, code)
        return self
    
    @allure.step("点击发送验证码")
    def click_send_code(self):
        """点击发送验证码按钮"""
        self.click(self.SEND_CODE_BUTTON)
        return self
    
    @allure.step("勾选用户协议")
    def check_agreement(self):
        """勾选用户协议"""
        # 先检查是否已勾选
        checkbox = self.find_element(self.AGREEMENT_CHECKBOX)
        is_checked = checkbox.get_attribute("checked") == "true"
        if not is_checked:
            self.click(self.AGREEMENT_CHECKBOX)
        return self
    
    @allure.step("取消勾选用户协议")
    def uncheck_agreement(self):
        """取消勾选用户协议"""
        checkbox = self.find_element(self.AGREEMENT_CHECKBOX)
        is_checked = checkbox.get_attribute("checked") == "true"
        if is_checked:
            self.click(self.AGREEMENT_CHECKBOX)
        return self
    
    @allure.step("点击注册按钮")
    def click_register(self):
        """点击注册按钮"""
        self.click(self.REGISTER_BUTTON)
        return self
    
    @allure.step("返回登录页面")
    def back_to_login(self):
        """返回登录页面"""
        self.click(self.BACK_TO_LOGIN)
        from pages.login_page import LoginPage
        return LoginPage(self.driver)
    
    @allure.step("完整注册流程")
    def register_with_email(self, email: str, password: str, verify_code: str = None):
        """
        完整的邮箱注册流程
        :param email: 邮箱地址
        :param password: 密码
        :param verify_code: 验证码（可选，如为None则跳过验证码步骤）
        :return: 注册成功返回HomePage，失败返回self
        """
        self.input_email(email)
        self.input_password(password)
        self.input_confirm_password(password)
        
        if verify_code:
            self.click_send_code()
            self.input_verify_code(verify_code)
        
        self.check_agreement()
        self.click_register()
        
        # 判断是否注册成功
        if self.is_register_success():
            from pages.home_page import HomePage
            return HomePage(self.driver)
        return self
    
    def is_register_success(self) -> bool:
        """判断是否注册成功"""
        try:
            # 检查是否跳转到首页
            self.wait_for_element_visible((AppiumBy.ID, "com.qianxin.pro:id/home_container"), timeout=5)
            return True
        except:
            return False
    
    def get_email_error(self) -> str:
        """获取邮箱错误提示"""
        try:
            return self.get_text(self.EMAIL_ERROR)
        except:
            return ""
    
    def get_password_error(self) -> str:
        """获取密码错误提示"""
        try:
            return self.get_text(self.PASSWORD_ERROR)
        except:
            return ""
    
    def get_code_error(self) -> str:
        """获取验证码错误提示"""
        try:
            return self.get_text(self.CODE_ERROR)
        except:
            return ""
    
    def is_email_valid_format(self, email: str) -> bool:
        """
        验证邮箱格式（牵心Pro规则：包含@即为合法）
        :param email: 邮箱地址
        :return: 是否合法
        """
        return "@" in email
    
    def is_on_register_page(self) -> bool:
        """判断是否在当前注册页面"""
        return self.is_element_present(self.PAGE_TITLE)
    
    def is_send_code_button_enabled(self) -> bool:
        """判断发送验证码按钮是否可点击"""
        try:
            btn = self.find_element(self.SEND_CODE_BUTTON)
            return btn.is_enabled()
        except:
            return False
    
    def get_send_code_button_text(self) -> str:
        """获取发送验证码按钮文字（用于判断倒计时）"""
        try:
            return self.get_text(self.SEND_CODE_BUTTON)
        except:
            return ""
