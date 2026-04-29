"""
离线监测页面对象
入口：首页金刚区「离线监测」（HomePage.click_service_by_name("离线监测")）
继承 VASBasePage，page_name = "离线监测"

页面交互流程：
  1. 进入页面 → 套餐列表展示 → 弹窗自动弹出（含设备信息、价格、立即开通按钮）
  2. 勾选协议 → 点击「立即开通」
  3. 订单确认弹窗（含支付方式选择、确认支付按钮）
  4. 选择支付方式 → 确认支付 → 支付跳转

原生元素（通过 ADB uiautomator dump 获取）：
  - 返回按钮：com.huiyun.care.viewerpro:id/back_btn
  - 页面标题：com.huiyun.care.viewerpro:id/title_content（文本"离线监测"）

WebView 元素（通过 Appium 从真实设备获取）：
  - 套餐列表：.package-list
  - 套餐项：.package（.active.package 表示选中，默认选中第一个）
  - 弹窗：.pupup（自动弹出）
  - 设备名称：.header .name
  - 设备状态：.dev-status
  - 切换设备：.toggle
  - 「立即开通」按钮：.buy_btn（含价格文本）
  - 协议复选框：.protocol .van-checkbox（默认 aria-checked="false"，需勾选才能购买）
  - 订单确认弹窗：.order-payment（点击立即开通后弹出）
    - 支付方式项：.pay-item（第一个支付宝，第二个微信）
    - 确认按钮：.order-payment .buy_btn
    - 关闭图标：.close-icon
"""
import time
import allure
from selenium.webdriver.common.by import By
from pages.vas_base_page import VASBasePage


class OfflineMonitorPage(VASBasePage):
    """
    离线监测页面
    继承 VASBasePage，封装离线监测页面特有的定位器和操作方法
    """

    # ==================== 套餐页面元素（进入页面后自动弹出弹窗） ====================

    # 套餐列表容器
    _PACKAGE_LIST = (By.CSS_SELECTOR, ".package-list")

    # 弹窗容器（自动弹出）
    _POPUP = (By.CSS_SELECTOR, ".pupup")

    # 「立即开通」按钮（弹窗内）
    _BUY_BUTTON = (By.CSS_SELECTOR, ".buy_btn")

    # 协议复选框（默认未选中，需勾选才能购买）
    _AGREEMENT_CHECKBOX = (By.CSS_SELECTOR, ".protocol .van-checkbox")

    # ==================== 订单确认弹窗元素（点击「立即开通」后弹出） ====================

    # 订单确认弹窗容器
    _ORDER_CONFIRM = (By.CSS_SELECTOR, ".order-payment")

    # 支付方式项（支付宝/微信）
    _PAY_ITEM = (By.CSS_SELECTOR, ".pay-item")

    # 订单确认弹窗内的确认按钮（用更精确的选择器区分弹窗内外的 .buy_btn）
    _ORDER_CONFIRM_PAY_BUTTON = (By.CSS_SELECTOR, ".order-payment .buy_btn")

    # 订单确认弹窗关闭图标
    _ORDER_CLOSE_ICON = (By.CSS_SELECTOR, ".close-icon")

    def __init__(self, driver):
        """初始化离线监测页面"""
        super().__init__(driver, page_name="离线监测")

    # ==================== 套餐页面操作 ====================

    def is_package_list_visible(self, timeout=10) -> bool:
        """检查套餐列表是否可见"""
        with allure.step("检查离线监测套餐列表是否可见"):
            return self.is_element_present(self._PACKAGE_LIST, timeout=timeout)

    def is_popup_displayed(self, timeout=5) -> bool:
        """检测弹窗是否显示"""
        with allure.step("检测离线监测弹窗是否显示"):
            return self.is_dialog_displayed(self._POPUP, timeout=timeout)

    def is_agreement_checked(self) -> bool:
        """检查协议复选框是否已选中"""
        checkbox = self.find_element(self._AGREEMENT_CHECKBOX)
        return checkbox.get_attribute("aria-checked") == "true"

    def check_agreement(self):
        """勾选协议复选框（如果未选中则通过 JS 点击选中）"""
        with allure.step("勾选协议复选框"):
            checkbox = self.find_element(self._AGREEMENT_CHECKBOX)
            if checkbox.get_attribute("aria-checked") != "true":
                self.driver.execute_script("arguments[0].click();", checkbox)
                time.sleep(0.5)
                print("[离线监测] 已勾选协议复选框")
            else:
                print("[离线监测] 协议复选框已选中，无需重复勾选")

    def click_open(self):
        """点击「立即开通」按钮"""
        with allure.step("点击「立即开通」按钮"):
            buy_btn = self.find_element(self._BUY_BUTTON, timeout=5)
            self.driver.execute_script("arguments[0].click();", buy_btn)
            print("[离线监测] 已点击立即开通")

    # ==================== 订单确认弹窗操作 ====================

    def is_order_confirm_displayed(self, timeout=5) -> bool:
        """检测订单确认弹窗是否显示"""
        with allure.step("检测订单确认弹窗是否显示"):
            try:
                el = self.find_element(self._ORDER_CONFIRM, timeout=timeout)
                return el.is_displayed()
            except Exception:
                return False

    def select_pay_method(self, method="alipay"):
        """
        选择支付方式
        :param method: 支付方式，"alipay" 或 "wechat"
        """
        with allure.step(f"选择支付方式: {method}"):
            items = self.find_elements(self._PAY_ITEM)
            if method == "alipay" and len(items) >= 1:
                self.driver.execute_script("arguments[0].click();", items[0])
                print("[离线监测] 已选择支付宝")
            elif method == "wechat" and len(items) >= 2:
                self.driver.execute_script("arguments[0].click();", items[1])
                print("[离线监测] 已选择微信支付")
            else:
                raise ValueError(f"无效的支付方式或支付选项不足: {method}, 共 {len(items)} 个选项")
            time.sleep(1)

    def click_confirm_pay(self, method="alipay") -> bool:
        """
        完整支付流程：勾选协议 → 立即开通 → 订单确认弹窗 → 选择支付方式 → 确认支付 → 验证跳转
        :param method: 支付方式，"alipay" 或 "wechat"
        :return: 支付跳转并返回成功返回 True
        """
        pay_name = "支付宝" if method == "alipay" else "微信"
        with allure.step(f"离线监测 - {pay_name}支付全流程"):
            # 勾选协议
            self.check_agreement()
            time.sleep(1)

            # 点击「立即开通」
            self.click_open()
            time.sleep(3)

            # 检测订单确认弹窗
            has_order_confirm = self.is_order_confirm_displayed(timeout=5)

            if has_order_confirm:
                # 有订单确认弹窗：选择支付方式 → 确认支付
                self.select_pay_method(method)

                # 切换到原生记录当前 Activity
                self.switch_to_native()
                original_activity = self.driver.current_activity
                print(f"[离线监测] 确认支付前 Activity: {original_activity}")

                # 切回 WEBVIEW 点击订单确认弹窗内的确认按钮
                self.switch_to_webview(page_name="离线监测")
                confirm_btn = self.find_element(self._ORDER_CONFIRM_PAY_BUTTON, timeout=5)
                self.driver.execute_script("arguments[0].click();", confirm_btn)
            else:
                # 没有订单确认弹窗，可能直接跳转支付
                print("[离线监测] 未检测到订单确认弹窗，可能直接跳转支付")
                self.switch_to_native()
                original_activity = self.driver.current_activity
                print(f"[离线监测] 支付前 Activity: {original_activity}")

            # 切换到原生检测支付跳转
            self.switch_to_native()
            if method == "wechat":
                return self._wait_wechat_redirect()
            else:
                return self._wait_alipay_redirect(original_activity)
