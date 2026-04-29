"""
智能服务总览页面对象
入口：首页金刚区「智能报警」
页面结构：原生标题栏 + WebView 渲染的服务卡片列表

页面交互流程：
  1. 从首页金刚区点击「智能报警」进入
  2. 页面展示 4 个子服务卡片（老人看护、宠物监测、厨房安全、室内外监测）
  3. 点击卡片进入对应子服务页面

原生元素（通过 ADB uiautomator dump 获取）：
  - 返回按钮：com.huiyun.care.viewerpro:id/back_btn
  - 页面标题：com.huiyun.care.viewerpro:id/title_content（文本"AI智能服务"）

WebView 元素（通过 Appium WEBVIEW 上下文获取）：
  - 容器：.container
  - 子服务卡片：.card.card1（老人看护）、.card.card2（宠物监测）、
                .card.card3（厨房安全）、.card.card4（室内外监测）
  - 卡片标题：.title
  - 卡片副标题：.subtitle
"""
import time
import allure
from selenium.webdriver.common.by import By
from pages.vas_base_page import VASBasePage


class SmartServicePage(VASBasePage):
    """
    智能服务总览页面
    继承 VASBasePage（页面包含 WebView，需要切换上下文操作卡片）
    封装 4 个子服务入口的定位器和点击方法
    """

    # ==================== WebView 元素定位 ====================

    # 服务列表容器（用于验证页面加载）
    _SERVICE_LIST = (By.CSS_SELECTOR, ".container .van-row")

    # 4 个子服务卡片
    _CARD_ELDER_CARE = (By.CSS_SELECTOR, ".card.card1")
    _CARD_PET_MONITOR = (By.CSS_SELECTOR, ".card.card2")
    _CARD_KITCHEN_SAFETY = (By.CSS_SELECTOR, ".card.card3")
    _CARD_INDOOR_MONITOR = (By.CSS_SELECTOR, ".card.card4")

    def __init__(self, driver):
        """初始化智能服务总览页面"""
        super().__init__(driver, page_name="AI智能服务")

    # ==================== 页面验证 ====================

    def is_service_list_visible(self, timeout=10) -> bool:
        """
        检查服务列表容器是否可见
        需在 WEBVIEW 上下文中调用
        :param timeout: 超时时间（秒），默认 10 秒
        :return: 服务列表可见返回 True
        """
        with allure.step("检查智能服务列表是否可见"):
            return self.is_element_present(self._SERVICE_LIST, timeout=timeout)

    # ==================== 子服务入口点击 ====================

    def click_elder_care(self):
        """
        点击「老人看护」卡片（.card.card1）
        需在 WEBVIEW 上下文中调用，使用 JS 点击 div 元素
        """
        with allure.step("点击「老人看护」卡片"):
            card = self.find_element(self._CARD_ELDER_CARE, timeout=5)
            self.driver.execute_script("arguments[0].click();", card)
            print("[智能服务] 已点击老人看护卡片")
            time.sleep(3)

    def click_pet_monitor(self):
        """
        点击「宠物监测」卡片（.card.card2）
        需在 WEBVIEW 上下文中调用，使用 JS 点击 div 元素
        """
        with allure.step("点击「宠物监测」卡片"):
            card = self.find_element(self._CARD_PET_MONITOR, timeout=5)
            self.driver.execute_script("arguments[0].click();", card)
            print("[智能服务] 已点击宠物监测卡片")
            time.sleep(3)

    def click_kitchen_safety(self):
        """
        点击「厨房安全」卡片（.card.card3）
        需在 WEBVIEW 上下文中调用，使用 JS 点击 div 元素
        """
        with allure.step("点击「厨房安全」卡片"):
            card = self.find_element(self._CARD_KITCHEN_SAFETY, timeout=5)
            self.driver.execute_script("arguments[0].click();", card)
            print("[智能服务] 已点击厨房安全卡片")
            time.sleep(3)

    def click_indoor_monitor(self):
        """
        点击「室内外监测」卡片（.card.card4）
        需在 WEBVIEW 上下文中调用，使用 JS 点击 div 元素
        """
        with allure.step("点击「室内外监测」卡片"):
            card = self.find_element(self._CARD_INDOOR_MONITOR, timeout=5)
            self.driver.execute_script("arguments[0].click();", card)
            print("[智能服务] 已点击室内外监测卡片")
            time.sleep(3)
