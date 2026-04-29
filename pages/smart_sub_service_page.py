"""
智能服务子服务页面基类
4 个子服务（老人看护、宠物监测、厨房安全、室内外监测）结构相同

页面交互流程：
  1. 从智能服务总览页面点击子服务卡片进入
  2. 页面自动弹出 .pupup 弹窗，显示「立即开通」按钮
  3. 点击「立即开通」→ 弹出套餐选择弹窗
  4. 套餐选择弹窗包含：套餐列表 + 支付方式（支付宝/微信）+ 确认支付按钮 + 协议复选框
  5. 选择支付方式 → 点击「确认支付」→ 支付跳转

WebView 元素（通过 Appium 从真实设备获取）：
  - 初始弹窗：.pupup（自动弹出）
  - 「立即开通」按钮：.content.pay-box .buy_btn
  - 套餐选择弹窗（点击立即开通后弹出）：
    - 套餐列表：.package-list
    - 套餐项：.package-item（active 表示选中）
    - 支付方式列表：.pay-list
    - 支付方式项：.pay-item（第一个支付宝 active，第二个微信）
    - 确认支付按钮：.pay-btn（文本"确认支付"）
    - 协议复选框：.agreement .van-checkbox（默认已选中）
    - 关闭图标：.van-popup__close-icon
"""
import time
import allure
from selenium.webdriver.common.by import By
from pages.vas_base_page import VASBasePage


class SmartSubServicePage(VASBasePage):
    """智能服务子服务页面基类"""

    # ==================== 初始弹窗元素 ====================

    # 弹窗容器（进入页面后自动弹出）
    _POPUP = (By.CSS_SELECTOR, ".pupup")

    # 「立即开通」按钮
    _OPEN_BUTTON = (By.CSS_SELECTOR, ".content.pay-box .buy_btn")

    # ==================== 套餐选择弹窗元素（点击立即开通后弹出） ====================

    # 套餐列表
    _PACKAGE_LIST = (By.CSS_SELECTOR, ".package-list")

    # 套餐项
    _PACKAGE_ITEM = (By.CSS_SELECTOR, ".package-item")

    # 支付方式项（第一个支付宝，第二个微信）
    _PAY_ITEM = (By.CSS_SELECTOR, ".pay-item")

    # 确认支付按钮
    _CONFIRM_PAY_BUTTON = (By.CSS_SELECTOR, ".pay-btn")

    # 关闭图标
    _CLOSE_ICON = (By.CSS_SELECTOR, ".van-popup__close-icon")

    def __init__(self, driver, page_name="智能子服务"):
        super().__init__(driver, page_name=page_name)

    def is_popup_displayed(self, timeout=5) -> bool:
        """检测初始弹窗是否显示"""
        with allure.step(f"检测{self.page_name}弹窗是否显示"):
            return self.is_element_present(self._POPUP, timeout=timeout)

    def click_open(self):
        """点击「立即开通」按钮，触发套餐选择弹窗"""
        with allure.step(f"点击{self.page_name}「立即开通」"):
            btn = self.find_element(self._OPEN_BUTTON, timeout=5)
            self.driver.execute_script("arguments[0].click();", btn)
            print(f"[{self.page_name}] 已点击立即开通")
            time.sleep(3)

    def is_package_list_visible(self, timeout=5) -> bool:
        """检测套餐选择弹窗是否显示"""
        with allure.step(f"检测{self.page_name}套餐选择弹窗"):
            return self.is_element_present(self._PACKAGE_LIST, timeout=timeout)

    def select_pay_method(self, method="alipay"):
        """选择支付方式"""
        with allure.step(f"选择支付方式: {method}"):
            items = self.find_elements(self._PAY_ITEM)
            if method == "alipay" and len(items) >= 1:
                self.driver.execute_script("arguments[0].click();", items[0])
                print(f"[{self.page_name}] 已选择支付宝")
            elif method == "wechat" and len(items) >= 2:
                self.driver.execute_script("arguments[0].click();", items[1])
                print(f"[{self.page_name}] 已选择微信支付")
            else:
                raise ValueError(f"支付选项不足: {len(items)} 个")
            time.sleep(1)

    def click_confirm_pay(self, method="alipay") -> bool:
        """
        完整支付流程：立即开通 → 套餐弹窗 → 选择支付方式 → 确认支付 → 验证跳转
        :param method: 支付方式，"alipay" 或 "wechat"
        :return: 支付跳转并返回成功返回 True
        """
        pay_name = "支付宝" if method == "alipay" else "微信"
        with allure.step(f"{self.page_name} - {pay_name}支付全流程"):
            # 点击「立即开通」触发套餐选择弹窗
            self.click_open()

            # 等待套餐选择弹窗出现
            assert self.is_package_list_visible(timeout=5), "套餐选择弹窗未弹出"

            # 选择支付方式
            self.select_pay_method(method)

            # 切换到原生记录当前 Activity
            self.switch_to_native()
            original_activity = self.driver.current_activity
            print(f"[{self.page_name}] 确认支付前 Activity: {original_activity}")

            # 切回 WEBVIEW 点击确认支付
            self.switch_to_webview(page_name=self.page_name)
            confirm_btn = self.find_element(self._CONFIRM_PAY_BUTTON, timeout=5)
            self.driver.execute_script("arguments[0].click();", confirm_btn)

            # 切换到原生检测支付跳转
            self.switch_to_native()
            if method == "wechat":
                return self._wait_wechat_redirect()
            else:
                return self._wait_alipay_redirect(original_activity)
