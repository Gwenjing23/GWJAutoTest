"""
终身云存储页面对象
入口：首页金刚区「终身云存储」（HomePage.click_service_by_name("终身云存储")）
继承 VASBasePage，page_name = "终身云存储"

页面交互流程：
  1. 从首页金刚区点击「终身云存储」进入
  2. 页面默认已选设备，不需要重新选择
  3. 点击「立即购买」图片按钮（.btn-box img）→ 直接跳转支付宝支付页面
  4. 从支付宝返回后可能弹出选择其他支付方式弹窗 → 不用管，直接 go_home() 返回首页
  5. 只有支付宝，不需要微信测试

原生元素（通过 ADB uiautomator dump 获取）：
  - 返回按钮：com.huiyun.care.viewerpro:id/back_btn
  - 页面标题：com.huiyun.care.viewerpro:id/title_content（文本"云存储"，注意不是"终身云存储"）

WebView 元素（通过 Appium 从真实设备获取）：
  - 设备选择 swiper：.swiper（默认已选设备，不需要操作）
  - 购买按钮区域：.btn-box
  - 购买按钮（图片按钮）：.btn-box img（第一个 img，没有文字，点击直接跳转支付宝）
  - 协议链接：.agreement（只是链接，不是复选框，不需要勾选）
  - 套餐信息：.packages
  - loading：.van-toast--loading
"""
import time
import allure
from selenium.webdriver.common.by import By
from pages.vas_base_page import VASBasePage


class LifetimeCloudPage(VASBasePage):
    """
    终身云存储页面
    继承 VASBasePage，封装终身云存储页面特有的定位器和操作方法
    """

    # ==================== WebView 页面元素 ====================

    # 设备选择 swiper（默认已选设备，不需要操作）
    _DEVICE_SWIPER = (By.CSS_SELECTOR, ".swiper")

    # 已选中的设备项（存在则表示有设备被选中）
    _SELECTED_DEVICE = (By.CSS_SELECTOR, ".item.select")

    # 购买按钮区域
    _BUY_BOX = (By.CSS_SELECTOR, ".btn-box")

    # 购买按钮（图片按钮，第一个 img，点击直接跳转支付宝）
    _BUY_BUTTON_IMG = (By.CSS_SELECTOR, ".btn-box img")

    # 套餐信息
    _PACKAGES = (By.CSS_SELECTOR, ".packages")

    # 协议链接（只是链接，不是复选框，不需要勾选）
    _AGREEMENT_LINK = (By.CSS_SELECTOR, ".agreement")

    def __init__(self, driver):
        """初始化终身云存储页面"""
        super().__init__(driver, page_name="终身云存储")

    # ==================== 页面操作 ====================

    def is_device_selected(self, timeout=5) -> bool:
        """
        检查是否有设备被选中
        通过检测 .item.select 元素是否存在判断
        :param timeout: 超时时间（秒）
        :return: 有设备被选中返回 True
        """
        with allure.step("检查终身云存储是否有设备被选中"):
            return self.is_element_present(self._SELECTED_DEVICE, timeout=timeout)

    def click_buy(self):
        """
        点击购买按钮（.btn-box img，用 JS 点击）
        该按钮是图片按钮，没有文字，点击后直接跳转支付宝
        """
        with allure.step("点击「立即购买」图片按钮"):
            buy_img = self.find_element(self._BUY_BUTTON_IMG, timeout=5)
            self.driver.execute_script("arguments[0].click();", buy_img)
            print("[终身云存储] 已点击立即购买图片按钮")

    def click_confirm_pay(self) -> bool:
        """
        购买 → 验证支付宝跳转（直接跳转，无订单确认弹窗）
        流程：切换到 NATIVE 记录 Activity → 切回 WEBVIEW 点击购买 → 切到 NATIVE 检测 Activity 变化
        只支持支付宝（_wait_alipay_redirect）
        :return: 支付跳转并返回成功返回 True
        """
        with allure.step("终身云存储 - 支付宝支付全流程"):
            # 切换到原生记录当前 Activity
            self.switch_to_native()
            original_activity = self.driver.current_activity
            print(f"[终身云存储] 购买前 Activity: {original_activity}")

            # 切回 WEBVIEW 点击购买按钮
            self.switch_to_webview(page_name="终身云存储")
            self.click_buy()

            # 切换到原生检测支付宝跳转
            self.switch_to_native()
            return self._wait_alipay_redirect(original_activity)
