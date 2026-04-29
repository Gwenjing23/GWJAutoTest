"""
设备云存储页面对象
设备云存储页面使用 WebView 渲染，操作 WebView 内元素前需切换到 WEBVIEW 上下文

页面交互流程：
  1. 进入页面 → loading 弹窗 → 消失后套餐弹窗自动弹出
  2. 套餐弹窗：勾选协议 → 点击「立即购买」
  3. 订单确认弹窗：显示套餐信息 + 支付方式选择 → 点击「确认开通」
  4. 跳转到第三方支付页面（支付宝/微信）
"""
import time
import allure
from selenium.webdriver.common.by import By
from pages.vas_base_page import VASBasePage


class CloudStoragePage(VASBasePage):
    """
    设备云存储页面
    继承 VASBasePage，封装设备云存储页面特有的定位器和操作方法
    """

    # ==================== 套餐弹窗元素（进入页面后自动弹出） ====================

    # 套餐列表容器
    _PACKAGE_LIST = (By.CSS_SELECTOR, ".packages.swiper-wrapper")

    # 套餐项
    _PACKAGE_ITEM = (By.CSS_SELECTOR, ".package.swiper-slide")

    # 「立即购买」按钮（套餐弹窗内）
    _BUY_BUTTON = (By.CSS_SELECTOR, ".popup-content button.van-button--primary")

    # 套餐弹窗容器
    _PACKAGE_POPUP = (By.CSS_SELECTOR, ".pupup")

    # 协议复选框（「购买即代表同意《云服务协议》」）
    _AGREEMENT_CHECKBOX = (By.CSS_SELECTOR, ".agreement-box .van-checkbox")

    # ==================== 订单确认弹窗元素（点击「立即购买」后弹出） ====================

    # 订单确认弹窗容器
    _ORDER_CONFIRM = (By.CSS_SELECTOR, ".order-payment")

    # 订单确认弹窗关闭图标
    _ORDER_CLOSE_ICON = (By.CSS_SELECTOR, ".order-payment .close-icon")

    # 支付方式列表
    _PAY_LIST = (By.CSS_SELECTOR, ".pay-list")

    # 支付方式项（支付宝/微信）
    _PAY_ITEM = (By.CSS_SELECTOR, ".pay-item")

    # 「确认开通」按钮（订单确认弹窗内，触发支付跳转）
    _CONFIRM_PAY_BUTTON = (By.CSS_SELECTOR, ".buy_btn")

    def __init__(self, driver):
        """初始化设备云存储页面"""
        super().__init__(driver, page_name="设备云存储")

    # ==================== 套餐弹窗操作 ====================

    def is_package_list_visible(self, timeout=10) -> bool:
        """检查套餐列表是否可见"""
        with allure.step("检查云存储套餐列表是否可见"):
            return self.is_element_present(self._PACKAGE_LIST, timeout=timeout)

    def click_package(self, index=0):
        """点击指定索引的套餐项"""
        with allure.step(f"点击第 {index + 1} 个云存储套餐"):
            items = self.find_elements(self._PACKAGE_ITEM)
            if items and index < len(items):
                items[index].click()
            else:
                raise IndexError(
                    f"套餐项索引 {index} 超出范围，当前共 {len(items)} 个套餐项"
                )

    def is_package_popup_displayed(self, timeout=5) -> bool:
        """检测套餐弹窗是否显示"""
        with allure.step("检测套餐弹窗是否显示"):
            return self.is_dialog_displayed(self._PACKAGE_POPUP, timeout=timeout)

    def is_agreement_checked(self) -> bool:
        """检查协议复选框是否已选中"""
        checkbox = self.find_element(self._AGREEMENT_CHECKBOX)
        return checkbox.get_attribute("aria-checked") == "true"

    def check_agreement(self):
        """勾选协议复选框（如果未选中则通过 JS 点击选中）"""
        with allure.step("勾选《云服务协议》复选框"):
            checkbox = self.find_element(self._AGREEMENT_CHECKBOX)
            if checkbox.get_attribute("aria-checked") != "true":
                self.driver.execute_script("arguments[0].click();", checkbox)
                time.sleep(0.5)
                print("[云存储] 已勾选协议复选框")
            else:
                print("[云存储] 协议复选框已选中，无需重复勾选")

    def click_buy(self):
        """点击「立即购买」按钮，触发订单确认弹窗"""
        with allure.step("点击「立即购买」按钮"):
            buy_btn = self.find_element(self._BUY_BUTTON)
            self.driver.execute_script("arguments[0].click();", buy_btn)

    # ==================== 订单确认弹窗操作 ====================

    def is_order_confirm_displayed(self, timeout=5) -> bool:
        """检测订单确认弹窗是否显示"""
        with allure.step("检测订单确认弹窗是否显示"):
            try:
                el = self.find_element(self._ORDER_CONFIRM, timeout=timeout)
                return el.is_displayed()
            except Exception:
                return False

    def close_order_confirm(self):
        """关闭订单确认弹窗（点击关闭图标）"""
        with allure.step("关闭订单确认弹窗"):
            close_icon = self.find_element(self._ORDER_CLOSE_ICON, timeout=5)
            self.driver.execute_script("arguments[0].click();", close_icon)

    def select_pay_method(self, method="alipay"):
        """
        选择支付方式
        :param method: 支付方式，"alipay" 或 "wechat"
        """
        with allure.step(f"选择支付方式: {method}"):
            items = self.find_elements(self._PAY_ITEM)
            if method == "alipay" and len(items) >= 1:
                self.driver.execute_script("arguments[0].click();", items[0])
                print("[云存储] 已选择支付宝")
            elif method == "wechat" and len(items) >= 2:
                self.driver.execute_script("arguments[0].click();", items[1])
                print("[云存储] 已选择微信支付")
            else:
                raise ValueError(f"无效的支付方式或支付选项不足: {method}, 共 {len(items)} 个选项")
            time.sleep(1)

    def click_confirm_pay(self, method="alipay") -> bool:
        """
        选择支付方式并点击「确认开通」按钮验证支付跳转
        :param method: 支付方式，"alipay" 或 "wechat"
        :return: 支付跳转并返回成功返回 True
        """
        pay_name = "支付宝" if method == "alipay" else "微信"
        with allure.step(f"选择{pay_name}并点击「确认开通」"):
            # 选择支付方式
            self.select_pay_method(method)

            # 切换到原生记录当前状态
            self.switch_to_native()
            original_activity = self.driver.current_activity
            print(f"[云存储] 确认开通前 Activity: {original_activity}")

            # 切回 WEBVIEW 点击确认开通按钮
            self.switch_to_webview(page_name="设备云存储")
            confirm_btn = self.find_element(self._CONFIRM_PAY_BUTTON, timeout=5)
            self.driver.execute_script("arguments[0].click();", confirm_btn)

            # 切换到原生检测支付跳转
            self.switch_to_native()
            if method == "wechat":
                return self._wait_wechat_redirect()
            else:
                return self._wait_alipay_redirect(original_activity)
