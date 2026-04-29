"""
流量充值页面对象
流量充值页面使用 WebView 渲染，操作 WebView 内元素前需切换到 WEBVIEW 上下文

页面交互流程（两个页面）：
  1. 设备选择页面：进入后首先显示，选择要充值的设备
     - 设备列表展示在线/离线设备
     - 点击在线设备进入套餐选择页面
  2. 套餐选择页面：选择套餐 → 选择支付方式 → 立即支付
     - 套餐类型 tab（即时流量/年套餐）
     - 套餐项列表
     - 支付方式选择（支付宝/微信）
     - 立即支付按钮
"""
import time
import allure
from selenium.webdriver.common.by import By
from pages.vas_base_page import VASBasePage


class TrafficRechargePage(VASBasePage):
    """
    流量充值页面
    继承 VASBasePage，封装流量充值页面特有的定位器和操作方法
    包含设备选择页面和套餐选择页面两个子页面
    """

    # ==================== 设备选择页面 WebView 元素 ====================

    # 页面容器
    _TRAFFIC_CONTAINER = (By.CSS_SELECTOR, ".traffic-container")

    # 卡号输入框
    _CARD_INPUT = (By.CSS_SELECTOR, ".input")

    # 下一步按钮（默认 disabled）
    _NEXT_BUTTON = (By.CSS_SELECTOR, ".button-box button")

    # 设备列表容器
    _DEVICE_LIST = (By.CSS_SELECTOR, ".device-list")

    # 设备项
    _DEVICE_ITEM = (By.CSS_SELECTOR, ".device-item")

    # 设备名称
    _DEVICE_NAME = (By.CSS_SELECTOR, ".device-name")

    # 设备状态（显示"在线"或"离线"）
    _DEVICE_ID = (By.CSS_SELECTOR, ".device-id")

    # ==================== 套餐选择页面 WebView 元素 ====================

    # 套餐容器
    _PACKAGE_CONTAINER = (By.CSS_SELECTOR, ".Packages")

    # 套餐类型 tab 容器
    _TABS = (By.CSS_SELECTOR, ".tabs")

    # 套餐类型 tab 项（"即时流量"默认 active，"年套餐"）
    _TAB_ITEM = (By.CSS_SELECTOR, ".tabs .tab")

    # 套餐项（active 表示选中）
    _PACKAGE_ITEM = (By.CSS_SELECTOR, ".package-item")

    # 套餐标题
    _PACKAGE_TITLE = (By.CSS_SELECTOR, ".package-item-title")

    # 套餐价格
    _PACKAGE_PRICE = (By.CSS_SELECTOR, ".package-item-price")

    # 支付方式区域
    _PAY_CONTENT = (By.CSS_SELECTOR, ".pay-content")

    # 支付方式项（第一个支付宝，第二个微信）
    _PAY_ITEM = (By.CSS_SELECTOR, ".pay-item")

    # 立即支付按钮
    _PAY_BUTTON = (By.CSS_SELECTOR, ".button-box button.van-button--primary")

    def __init__(self, driver):
        """初始化流量充值页面"""
        super().__init__(driver, page_name="流量充值")

    # ==================== 设备选择页面操作 ====================

    def is_device_list_visible(self, timeout=10) -> bool:
        """
        检查设备列表是否可见
        需在 WEBVIEW 上下文中调用
        :param timeout: 超时时间（秒），默认 10 秒
        :return: 设备列表可见返回 True
        """
        with allure.step("检查设备列表是否可见"):
            return self.is_element_present(self._DEVICE_LIST, timeout=timeout)

    def click_online_device(self):
        """
        点击在线设备（通过 device-id 文本为"在线"的设备项）
        需在 WEBVIEW 上下文中调用
        遍历设备列表，找到状态为"在线"的设备并点击
        """
        with allure.step("点击在线设备"):
            items = self.find_elements(self._DEVICE_ITEM)
            for item in items:
                try:
                    status_el = item.find_element(By.CSS_SELECTOR, ".device-id")
                    if "在线" in status_el.text:
                        self.driver.execute_script("arguments[0].click();", item)
                        print("[流量充值] 已点击在线设备")
                        time.sleep(2)
                        return
                except Exception:
                    continue
            raise Exception("未找到在线设备，所有设备可能都离线")

    # ==================== 套餐选择页面操作 ====================

    def is_package_list_visible(self, timeout=10) -> bool:
        """
        检查套餐列表是否可见
        需在 WEBVIEW 上下文中调用
        :param timeout: 超时时间（秒），默认 10 秒
        :return: 套餐列表可见返回 True
        """
        with allure.step("检查流量套餐列表是否可见"):
            return self.is_element_present(self._PACKAGE_CONTAINER, timeout=timeout)

    def click_package(self, index=0):
        """
        点击指定索引的套餐项
        需在 WEBVIEW 上下文中调用，使用 JS 点击 div 元素
        :param index: 套餐项索引，默认点击第一个套餐（index=0）
        """
        with allure.step(f"点击第 {index + 1} 个流量套餐"):
            items = self.find_elements(self._PACKAGE_ITEM)
            if items and index < len(items):
                self.driver.execute_script("arguments[0].click();", items[index])
                print(f"[流量充值] 已点击第 {index + 1} 个套餐")
                time.sleep(1)
            else:
                raise IndexError(
                    f"套餐项索引 {index} 超出范围，当前共 {len(items)} 个套餐项"
                )

    def select_pay_method(self, method="alipay"):
        """
        选择支付方式
        :param method: 支付方式，"alipay" 或 "wechat"
        """
        with allure.step(f"选择支付方式: {method}"):
            items = self.find_elements(self._PAY_ITEM)
            if method == "alipay" and len(items) >= 1:
                self.driver.execute_script("arguments[0].click();", items[0])
                print("[流量充值] 已选择支付宝")
            elif method == "wechat" and len(items) >= 2:
                self.driver.execute_script("arguments[0].click();", items[1])
                print("[流量充值] 已选择微信支付")
            else:
                raise ValueError(
                    f"无效的支付方式或支付选项不足: {method}, 共 {len(items)} 个选项"
                )
            time.sleep(1)

    def click_pay(self):
        """
        点击「立即支付」按钮
        需在 WEBVIEW 上下文中调用，使用 JS 点击
        """
        with allure.step("点击「立即支付」按钮"):
            pay_btn = self.find_element(self._PAY_BUTTON, timeout=5)
            self.driver.execute_script("arguments[0].click();", pay_btn)
            print("[流量充值] 已点击立即支付")

    def click_confirm_pay(self, method="alipay") -> bool:
        """
        选择支付方式 → 点击立即支付 → 验证支付跳转
        :param method: 支付方式，"alipay" 或 "wechat"
        :return: 支付跳转并返回成功返回 True
        """
        pay_name = "支付宝" if method == "alipay" else "微信"
        with allure.step(f"选择{pay_name}并点击「立即支付」"):
            # 选择支付方式
            self.select_pay_method(method)

            # 切换到原生记录当前状态
            self.switch_to_native()
            original_activity = self.driver.current_activity
            print(f"[流量充值] 支付前 Activity: {original_activity}")

            # 切回 WEBVIEW 点击立即支付按钮
            self.switch_to_webview(page_name="流量充值")
            self.click_pay()

            # 切换到原生检测支付跳转
            self.switch_to_native()
            if method == "wechat":
                return self._wait_wechat_redirect()
            else:
                return self._wait_alipay_redirect(original_activity)
