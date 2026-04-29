"""
牵心Pro - 验证码页面
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy
from utils.base_page import BasePage


class VerifyCodePage(BasePage):
    """验证码输入页面"""
    
    # ===== 页面元素定位 =====
    
    # 页面标题
    PAGE_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[contains(@text, '验证码')]")
    
    # 验证码输入框（可能有多个输入框或一个整体输入框）
    VERIFY_CODE_INPUT = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/verify_code_et")
    
    # 倒计时提示
    COUNTDOWN_TEXT = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/countdown_tv")
    
    # 重新发送按钮
    RESEND_BUTTON = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/resend_btn")
    
    # 确认按钮
    CONFIRM_BUTTON = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/confirm_btn")
    
    # 返回按钮
    BACK_BUTTON = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/back_iv")
    
    # 错误提示
    ERROR_MESSAGE = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/error_msg_tv")
    
    @allure.step("输入验证码: {code}")
    def input_verify_code(self, code: str):
        """输入验证码"""
        self.send_keys(self.VERIFY_CODE_INPUT, code)
        return self
    
    @allure.step("点击确认")
    def click_confirm(self):
        """点击确认按钮"""
        self.click(self.CONFIRM_BUTTON)
        return self
    
    @allure.step("点击重新发送")
    def click_resend(self):
        """点击重新发送验证码"""
        self.click(self.RESEND_BUTTON)
        return self
    
    @allure.step("返回上一页")
    def click_back(self):
        """点击返回按钮"""
        self.click(self.BACK_BUTTON)
        from pages.login_page import LoginPage
        return LoginPage(self.driver)
    
    def get_countdown_text(self) -> str:
        """获取倒计时文字"""
        try:
            return self.get_text(self.COUNTDOWN_TEXT)
        except:
            return ""
    
    def get_error_message(self) -> str:
        """获取错误提示"""
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except:
            return ""
    
    def is_resend_enabled(self) -> bool:
        """判断重新发送按钮是否可点击"""
        try:
            btn = self.find_element(self.RESEND_BUTTON)
            return btn.is_enabled()
        except:
            return False
    
    def is_on_verify_page(self) -> bool:
        """判断是否在验证码页面"""
        return self.is_element_present(self.VERIFY_CODE_INPUT, timeout=3)
