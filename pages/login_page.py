"""
牵心Pro - 登录页面
基于真实APP UI元素定位
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy
from utils.base_page import BasePage


class LoginPage(BasePage):
    """登录页面 - 包含邮箱/手机号登录"""
    
    # ===== 页面元素定位（基于真实UI获取） =====
    
    # 页面标题和副标题
    LOGIN_TITLE = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_title_text")
    SUBTITLE = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/test_env_tag")
    
    # 账号输入（支持手机号或邮箱）
    ACCOUNT_INPUT = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_account_et")
    
    # 用户协议
    AGREEMENT_CHECKBOX = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/checkbox_user_agreenment")
    AGREEMENT_TEXT = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/user_agreenment")
    
    # 继续按钮
    CONTINUE_BUTTON = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_but")
    
    # 第三方登录
    WECHAT_LOGIN = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/wechat_login")
    QQ_LOGIN = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/qq_login")
    SINA_LOGIN = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/sina_login")
    
    # 分割线
    OR_DIVIDER = (AppiumBy.XPATH, "//android.widget.TextView[@text='OR']")
    
    @allure.step("输入账号: {account}")
    def input_account(self, account: str):
        """输入账号（手机号或邮箱）"""
        self.send_keys(self.ACCOUNT_INPUT, account)
        return self
    
    @allure.step("勾选用户协议")
    def check_agreement(self):
        """勾选用户协议"""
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
    
    @allure.step("点击继续按钮")
    def click_continue(self):
        """点击继续按钮"""
        self.click(self.CONTINUE_BUTTON)
        return self
    
    @allure.step("使用邮箱登录: {email}")
    def login_with_email(self, email: str):
        """
        使用邮箱登录
        :param email: 邮箱地址
        :return: 验证码页面或self
        """
        self.input_account(email)
        self.check_agreement()
        self.click_continue()
        
        # 判断是否进入验证码页面
        if self.is_element_present((AppiumBy.ID, "com.huiyun.care.viewerpro:id/verify_code_et"), timeout=3):
            from pages.verify_code_page import VerifyCodePage
            return VerifyCodePage(self.driver)
        return self
    
    @allure.step("使用手机号登录: {phone}")
    def login_with_phone(self, phone: str):
        """
        使用手机号登录
        :param phone: 手机号
        :return: 验证码页面或self
        """
        self.input_account(phone)
        self.check_agreement()
        self.click_continue()
        
        if self.is_element_present((AppiumBy.ID, "com.huiyun.care.viewerpro:id/verify_code_et"), timeout=3):
            from pages.verify_code_page import VerifyCodePage
            return VerifyCodePage(self.driver)
        return self
    
    @allure.step("点击微信登录")
    def click_wechat_login(self):
        """点击微信登录"""
        self.click(self.WECHAT_LOGIN)
        return self
    
    @allure.step("点击QQ登录")
    def click_qq_login(self):
        """点击QQ登录"""
        self.click(self.QQ_LOGIN)
        return self
    
    @allure.step("点击微博登录")
    def click_sina_login(self):
        """点击微博登录"""
        self.click(self.SINA_LOGIN)
        return self
    
    def is_on_login_page(self) -> bool:
        """判断是否在登录页面"""
        return self.is_element_present(self.LOGIN_TITLE)
    
    def get_login_title(self) -> str:
        """获取登录页面标题"""
        return self.get_text(self.LOGIN_TITLE)
    
    def is_agreement_checked(self) -> bool:
        """判断用户协议是否已勾选"""
        checkbox = self.find_element(self.AGREEMENT_CHECKBOX)
        return checkbox.get_attribute("checked") == "true"
    
    def is_continue_button_enabled(self) -> bool:
        """判断继续按钮是否可点击"""
        try:
            btn = self.find_element(self.CONTINUE_BUTTON)
            return btn.is_enabled()
        except:
            return False
    
    @staticmethod
    def is_valid_email_format(email: str) -> bool:
        """
        验证邮箱格式（牵心Pro规则：包含@即为合法）
        :param email: 邮箱地址
        :return: 是否合法
        """
        return "@" in email
    
    @staticmethod
    def is_valid_phone_format(phone: str) -> bool:
        """
        验证手机号格式（简单校验：11位数字）
        :param phone: 手机号
        :return: 是否合法
        """
        return len(phone) == 11 and phone.isdigit()
    
    @allure.step("处理隐私政策弹窗")
    def handle_privacy_popup(self):
        """处理首次启动的隐私政策弹窗"""
        # 隐私政策弹窗的"同意并继续"按钮
        agree_btn = (AppiumBy.XPATH, "//android.widget.Button[@text='同意并继续']")
        try:
            if self.is_element_present(agree_btn, timeout=5):
                self.click(agree_btn)
                allure.attach("已点击同意并继续", "隐私政策处理")
        except:
            pass  # 没有弹窗则忽略
        return self
    
    @allure.step("等待进入登录页面")
    def wait_for_login_page(self, timeout: int = 15) -> bool:
        """
        等待进入登录页面（处理广告页）
        :param timeout: 超时时间
        :return: 是否成功进入
        """
        import time
        start = time.time()
        while time.time() - start < timeout:
            try:
                if self.is_element_present(self.LOGIN_TITLE, timeout=1):
                    return True
            except:
                pass
            time.sleep(1)
        return False
