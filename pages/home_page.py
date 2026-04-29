"""
首页列表页面对象
包含首页元素定位和操作方法
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.base_page import BasePage
import allure


class HomePage(BasePage):
    """首页页面对象"""
    
    # ==================== 页面元素定位 ====================
    
    # 顶部栏
    TITLE_LOGO = (By.ID, "com.huiyun.care.viewerpro:id/careLogo")
    MULTI_SCREEN_BTN = (By.ID, "com.huiyun.care.viewerpro:id/multiScreenBtn")
    ADD_DEVICE_BTN = (By.ID, "com.huiyun.care.viewerpro:id/addIconIv")
    
    # 金刚区服务入口
    SERVICE_ICON = (By.ID, "com.huiyun.care.viewerpro:id/service_icon")
    SERVICE_NAME = (By.ID, "com.huiyun.care.viewerpro:id/service_name")
    
    # Banner广告
    BANNER_LAYOUT = (By.ID, "com.huiyun.care.viewerpro:id/banner_layout")
    BANNER_IMAGE = (By.ID, "com.huiyun.care.viewerpro:id/banner_image")
    BANNER_CLOSE = (By.XPATH, "//android.widget.ImageView[@bounds='[962,566][1041,645]']")
    
    # 设备列表
    DEVICE_LIST_RV = (By.ID, "com.huiyun.care.viewerpro:id/device_list_rv")
    DEVICE_CARD = (By.XPATH, "//android.view.ViewGroup[@clickable='true' and contains(@bounds,'944')]")
    DEVICE_NAME = (By.ID, "com.huiyun.care.viewerpro:id/deviceNameTv")
    
    # 设备卡片操作按钮
    PLAY_BTN = (By.ID, "com.huiyun.care.viewerpro:id/playBtn")
    SHARE_BTN = (By.ID, "com.huiyun.care.viewerpro:id/shareBtn")
    CLOUD_BTN = (By.ID, "com.huiyun.care.viewerpro:id/cloudIv")
    CLOUD_TEXT = (By.ID, "com.huiyun.care.viewerpro:id/cloudTv")
    MSG_BTN = (By.ID, "com.huiyun.care.viewerpro:id/msgIv")
    MSG_TEXT = (By.ID, "com.huiyun.care.viewerpro:id/msgTv")
    SETTING_BTN = (By.ID, "com.huiyun.care.viewerpro:id/settingIv")
    SETTING_TEXT = (By.ID, "com.huiyun.care.viewerpro:id/settingTv")
    
    # 底部导航栏
    HOME_TAB = (By.ID, "com.huiyun.care.viewerpro:id/device_layout")
    CLOUD_PLAYBACK_TAB = (By.ID, "com.huiyun.care.viewerpro:id/playback_layout")
    MESSAGE_TAB = (By.ID, "com.huiyun.care.viewerpro:id/message_layout")
    ME_TAB = (By.ID, "com.huiyun.care.viewerpro:id/user_layout")
    
    # 刷新布局
    REFRESH_LAYOUT = (By.ID, "com.huiyun.care.viewerpro:id/smartRefreshLayout")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    # ==================== 页面操作方法 ====================
    
    @allure.step("等待首页加载完成")
    def wait_for_home_page(self, timeout=10):
        """等待首页加载完成"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(self.TITLE_LOGO)
            )
            return True
        except:
            return False
    
    @allure.step("获取页面标题")
    def get_page_title(self):
        """获取页面标题"""
        return self.get_text(self.TITLE_LOGO)
    
    @allure.step("点击多画面按钮")
    def click_multi_screen(self):
        """点击多画面按钮"""
        self.click(self.MULTI_SCREEN_BTN)
    
    @allure.step("点击添加设备按钮")
    def click_add_device(self):
        """点击添加设备按钮"""
        self.click(self.ADD_DEVICE_BTN)
    
    @allure.step("下拉刷新列表")
    def pull_to_refresh(self):
        """下拉刷新列表"""
        # 从屏幕顶部向下滑动
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = size['height'] // 4
        end_y = size['height'] // 2
        
        self.swipe(start_x, start_y, start_x, end_y)
    
    @allure.step("上滑查看设备列表")
    def scroll_up_to_see_more(self):
        """上滑查看更多设备"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = size['height'] * 0.7
        end_y = size['height'] * 0.3
        
        self.swipe(start_x, start_y, start_x, end_y)
    
    @allure.step("点击设备卡片播放按钮")
    def click_device_play(self):
        """点击设备卡片播放按钮"""
        self.click(self.PLAY_BTN)
    
    @allure.step("点击设备卡片云存按钮")
    def click_device_cloud(self):
        """点击设备卡片云存按钮"""
        self.click(self.CLOUD_BTN)
    
    @allure.step("点击设备卡片消息按钮")
    def click_device_message(self):
        """点击设备卡片消息按钮"""
        self.click(self.MSG_BTN)
    
    @allure.step("点击设备卡片更多按钮")
    def click_device_setting(self):
        """点击设备卡片更多/设置按钮"""
        self.click(self.SETTING_BTN)
    
    @allure.step("点击设备卡片分享按钮")
    def click_device_share(self):
        """点击设备卡片分享按钮"""
        self.click(self.SHARE_BTN)
    
    @allure.step("获取设备名称")
    def get_device_name(self):
        """获取设备名称"""
        return self.get_text(self.DEVICE_NAME)
    
    @allure.step("检查设备是否存在")
    def is_device_exist(self):
        """检查设备是否存在"""
        return self.is_element_exist(self.DEVICE_CARD)
    
    @allure.step("点击金刚区服务")
    def click_service_by_name(self, service_name):
        """根据名称点击金刚区服务"""
        xpath = f"//android.widget.TextView[@resource-id='com.huiyun.care.viewerpro:id/service_name' and @text='{service_name}']"
        self.click((By.XPATH, xpath))
    
    @allure.step("点击Banner广告")
    def click_banner(self):
        """点击Banner广告"""
        self.click(self.BANNER_LAYOUT)
    
    @allure.step("关闭Banner广告")
    def close_banner(self):
        """关闭Banner广告"""
        if self.is_element_exist(self.BANNER_CLOSE):
            self.click(self.BANNER_CLOSE)
    
    @allure.step("切换到首页Tab")
    def switch_to_home_tab(self):
        """切换到首页Tab"""
        self.click(self.HOME_TAB)
    
    @allure.step("切换到云回看Tab")
    def switch_to_cloud_playback_tab(self):
        """切换到云回看Tab"""
        self.click(self.CLOUD_PLAYBACK_TAB)
    
    @allure.step("切换到消息Tab")
    def switch_to_message_tab(self):
        """切换到消息Tab"""
        self.click(self.MESSAGE_TAB)
    
    @allure.step("切换到我Tab")
    def switch_to_me_tab(self):
        """切换到我Tab"""
        self.click(self.ME_TAB)
    
    @allure.step("获取云存按钮状态")
    def get_cloud_status_text(self):
        """获取云存按钮状态文字"""
        return self.get_text(self.CLOUD_TEXT)
    
    @allure.step("检查消息按钮是否有红点")
    def has_message_red_dot(self):
        """检查消息按钮是否有红点提示"""
        # 通过检查消息图标是否有红点标记来判断
        # 这里简化处理，实际可以通过截图对比或检查特定元素
        return False
