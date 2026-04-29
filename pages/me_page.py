"""
牵心Pro - 个人中心页面（底部【我】标签）
基于真实APP UI元素定位
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy
from utils.base_page import BasePage


class MePage(BasePage):
    """个人中心页面 - 底部【我】标签页"""
    
    # ===== 底部导航栏 =====
    TAB_HOME = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/device_layout")  # 首页
    TAB_PLAYBACK = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/playback_layout")  # 云回看
    TAB_MESSAGE = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/message_layout")  # 消息
    TAB_ME = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/user_layout")  # 我
    
    # ===== 顶部用户信息区 =====
    PROFILE_PHOTO = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/profile_photo_iv")  # 头像
    NICKNAME = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/nickname_tv")  # 昵称
    USER_SETTING = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/user_setting_iv")  # 设置按钮
    SIGN_INTEGRAL = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/sign_integral_tv")  # 心钻数量
    SIGN_IN_BUTTON = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/other_ad_layout")  # 签到领心钻
    
    # ===== 更多服务区 =====
    SERVICE_TRAFFIC = (AppiumBy.XPATH, "//*[@text='流量充值']")  # 流量充值
    SERVICE_SMS = (AppiumBy.XPATH, "//*[@text='短信报警']")  # 短信报警
    SERVICE_CLOUD = (AppiumBy.XPATH, "//*[@text='云存储']")  # 云存储
    SERVICE_CUSTOMER = (AppiumBy.XPATH, "//*[@text='客服中心']")  # 客服中心
    
    # ===== 功能列表区 =====
    MENU_ORDER = (AppiumBy.XPATH, "//*[@text='订单']")  # 订单
    MENU_ALBUM = (AppiumBy.XPATH, "//*[@text='相册']")  # 相册
    MENU_COUPON = (AppiumBy.XPATH, "//*[@text='我的券包']")  # 我的券包
    MENU_NOTIFICATION = (AppiumBy.XPATH, "//*[@text='通知设置']")  # 通知设置
    MENU_HELP = (AppiumBy.XPATH, "//*[@text='帮助与反馈']")  # 帮助与反馈
    MENU_CLEAR_CACHE = (AppiumBy.XPATH, "//*[@text='清理缓存']")  # 清理缓存
    CACHE_SIZE = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/cache_size_tv")  # 缓存大小
    MENU_ABOUT = (AppiumBy.XPATH, "//*[@text='关于']")  # 关于
    
    @allure.step("点击底部【我】标签")
    def click_me_tab(self):
        """点击底部导航栏的【我】"""
        self.click(self.TAB_ME)
        return self
    
    @allure.step("点击底部【首页】标签")
    def click_home_tab(self):
        """点击底部导航栏的【首页】"""
        self.click(self.TAB_HOME)
        return self
    
    @allure.step("点击底部【云回看】标签")
    def click_playback_tab(self):
        """点击底部导航栏的【云回看】"""
        self.click(self.TAB_PLAYBACK)
        return self
    
    @allure.step("点击底部【消息】标签")
    def click_message_tab(self):
        """点击底部导航栏的【消息】"""
        self.click(self.TAB_MESSAGE)
        return self
    
    @allure.step("点击头像")
    def click_profile_photo(self):
        """点击用户头像"""
        self.click(self.PROFILE_PHOTO)
        return self
    
    @allure.step("点击设置按钮")
    def click_setting(self):
        """点击右上角设置按钮"""
        self.click(self.USER_SETTING)
        return self
    
    @allure.step("点击签到领心钻")
    def click_sign_in(self):
        """点击签到领心钻按钮"""
        self.click(self.SIGN_IN_BUTTON)
        return self
    
    @allure.step("获取心钻数量")
    def get_integral_count(self) -> str:
        """获取当前心钻数量"""
        return self.get_text(self.SIGN_INTEGRAL)
    
    @allure.step("获取昵称")
    def get_nickname(self) -> str:
        """获取用户昵称"""
        return self.get_text(self.NICKNAME)
    
    @allure.step("点击订单")
    def click_order(self):
        """点击订单入口"""
        self.click(self.MENU_ORDER)
        return self
    
    @allure.step("点击相册")
    def click_album(self):
        """点击相册入口"""
        self.click(self.MENU_ALBUM)
        return self
    
    @allure.step("点击我的券包")
    def click_coupon(self):
        """点击我的券包入口"""
        self.click(self.MENU_COUPON)
        return self
    
    @allure.step("点击通知设置")
    def click_notification(self):
        """点击通知设置入口"""
        self.click(self.MENU_NOTIFICATION)
        return self
    
    @allure.step("点击帮助与反馈")
    def click_help(self):
        """点击帮助与反馈入口"""
        self.click(self.MENU_HELP)
        return self
    
    @allure.step("点击清理缓存")
    def click_clear_cache(self):
        """点击清理缓存入口"""
        self.click(self.MENU_CLEAR_CACHE)
        return self
    
    @allure.step("获取缓存大小")
    def get_cache_size(self) -> str:
        """获取当前缓存大小"""
        return self.get_text(self.CACHE_SIZE)
    
    @allure.step("点击关于")
    def click_about(self):
        """点击关于入口"""
        self.click(self.MENU_ABOUT)
        return self
    
    @allure.step("点击流量充值")
    def click_service_traffic(self):
        """点击流量充值服务"""
        self.click(self.SERVICE_TRAFFIC)
        return self
    
    @allure.step("点击短信报警")
    def click_service_sms(self):
        """点击短信报警服务"""
        self.click(self.SERVICE_SMS)
        return self
    
    @allure.step("点击云存储")
    def click_service_cloud(self):
        """点击云存储服务"""
        self.click(self.SERVICE_CLOUD)
        return self
    
    @allure.step("点击客服中心")
    def click_service_customer(self):
        """点击客服中心服务"""
        self.click(self.SERVICE_CUSTOMER)
        return self
    
    def is_on_me_page(self) -> bool:
        """判断是否在当前个人中心页面"""
        return self.is_element_present(self.NICKNAME) or self.is_element_present(self.PROFILE_PHOTO)
    
    @allure.step("等待进入个人中心页面")
    def wait_for_me_page(self, timeout: int = 10) -> bool:
        """等待进入个人中心页面"""
        import time
        start = time.time()
        while time.time() - start < timeout:
            try:
                if self.is_element_present(self.NICKNAME, timeout=1):
                    return True
            except:
                pass
            time.sleep(0.5)
        return False
    
    @allure.step("页面下滑")
    def scroll_down(self):
        """页面向下滑动"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = size['height'] * 0.7
        end_y = size['height'] * 0.3
        self.driver.swipe(start_x, start_y, start_x, end_y, 500)
        return self
    
    @allure.step("页面上滑")
    def scroll_up(self):
        """页面向上滑动"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = size['height'] * 0.3
        end_y = size['height'] * 0.7
        self.driver.swipe(start_x, start_y, start_x, end_y, 500)
        return self
