"""
短信报警页面对象
短信报警页面使用 WebView 渲染，操作 WebView 内元素前需切换到 WEBVIEW 上下文

页面交互流程：
  1. 从我的页面「短信报警」入口进入
  2. 页面直接展示套餐列表（300条/150条/50条/500条）
  3. 点击套餐内的「购买」按钮 → 弹出支付方式选择弹窗
  4. 选择支付方式（微信/支付宝）→ 直接跳转支付

原生元素（通过 ADB uiautomator dump 获取）：
  - 返回按钮：com.huiyun.care.viewerpro:id/back_btn
  - 页面标题：com.huiyun.care.viewerpro:id/title_content（文本"短信报警"）

WebView 元素（通过 Appium WEBVIEW 上下文获取）：
  - 页面容器：#scloud
  - 套餐列表：.nav-tab.v1
  - 套餐项：.nav-tab.v1 .tab（id 属性：146/145/144/147）
  - 购买按钮：套餐项内的 i 标签（文本"购买"）
  - 支付方式弹窗 - 微信：.level-main[type='weixin']
  - 支付方式弹窗 - 支付宝：.level-main[type='alipay']
  - 弹窗关闭按钮：.menu-close .icon-close
"""
import time
import allure
from selenium.webdriver.common.by import By
from pages.vas_base_page import VASBasePage


class SmsAlarmPage(VASBasePage):
    """
    短信报警页面
    继承 VASBasePage，封装短信报警页面特有的定位器和操作方法
    """

    # ==================== WebView 元素定位 ====================

    # 套餐列表容器
    _PACKAGE_LIST = (By.CSS_SELECTOR, ".nav-tab.v1")

    # 套餐项（共 4 个：300条/150条/50条/500条）
    _PACKAGE_ITEM = (By.CSS_SELECTOR, ".nav-tab.v1 .tab")

    # 购买按钮（套餐项内的 i 标签，文本"购买"）
    _BUY_BUTTON = (By.CSS_SELECTOR, ".nav-tab.v1 .tab i:last-child")

    # 支付方式弹窗 - 微信
    _PAY_WECHAT = (By.CSS_SELECTOR, ".level-main[type='weixin']")

    # 支付方式弹窗 - 支付宝
    _PAY_ALIPAY = (By.CSS_SELECTOR, ".level-main[type='alipay']")

    # 支付方式弹窗关闭按钮
    _PAY_DIALOG_CLOSE = (By.CSS_SELECTOR, ".menu-close .icon-close")

    def __init__(self, driver):
        """初始化短信报警页面"""
        super().__init__(driver, page_name="短信报警")

    # ==================== 套餐操作 ====================

    def is_package_list_visible(self, timeout=10) -> bool:
        """
        检查套餐列表是否可见
        需在 WEBVIEW 上下文中调用
        :param timeout: 超时时间（秒），默认 10 秒
        :return: 套餐列表可见返回 True
        """
        with allure.step("检查短信报警套餐列表是否可见"):
            return self.is_element_present(self._PACKAGE_LIST, timeout=timeout)

    def click_buy(self, index=0):
        """
        点击指定套餐的「购买」按钮
        需在 WEBVIEW 上下文中调用，使用 JS 点击 i 标签
        :param index: 套餐索引，默认点击第一个套餐（index=0，即 300 条推荐套餐）
        """
        with allure.step(f"点击第 {index + 1} 个套餐的「购买」按钮"):
            buy_buttons = self.find_elements(self._BUY_BUTTON)
            if buy_buttons and index < len(buy_buttons):
                self.driver.execute_script("arguments[0].click();", buy_buttons[index])
                print(f"[短信报警] 已点击第 {index + 1} 个套餐的购买按钮")
                time.sleep(2)
            else:
                raise IndexError(
                    f"购买按钮索引 {index} 超出范围，当前共 {len(buy_buttons)} 个购买按钮"
                )

    # ==================== 支付方式弹窗操作 ====================

    def select_pay_method(self, method="alipay"):
        """
        选择支付方式（点击后直接跳转支付）
        :param method: 支付方式，"alipay" 或 "wechat"
        """
        with allure.step(f"选择支付方式: {method}"):
            if method == "alipay":
                pay_btn = self.find_element(self._PAY_ALIPAY, timeout=5)
            elif method == "wechat":
                pay_btn = self.find_element(self._PAY_WECHAT, timeout=5)
            else:
                raise ValueError(f"无效的支付方式: {method}，仅支持 alipay 或 wechat")
            self.driver.execute_script("arguments[0].click();", pay_btn)
            pay_name = "支付宝" if method == "alipay" else "微信"
            print(f"[短信报警] 已选择{pay_name}")
            time.sleep(1)

    def click_confirm_pay(self, method="alipay") -> bool:
        """
        点击购买 → 选择支付方式 → 验证支付跳转
        :param method: 支付方式，"alipay" 或 "wechat"
        :return: 支付跳转并返回成功返回 True
        """
        pay_name = "支付宝" if method == "alipay" else "微信"
        with allure.step(f"点击购买并选择{pay_name}支付"):
            # 点击第一个套餐的购买按钮，弹出支付方式弹窗
            self.click_buy(index=0)

            # 切换到原生记录当前状态
            self.switch_to_native()
            original_activity = self.driver.current_activity
            print(f"[短信报警] 支付前 Activity: {original_activity}")

            # 切回 WEBVIEW 选择支付方式（选择后直接跳转支付）
            self.switch_to_webview(page_name="短信报警")
            self.select_pay_method(method)

            # 切换到原生检测支付跳转
            self.switch_to_native()
            if method == "wechat":
                return self._wait_wechat_redirect()
            else:
                return self._wait_alipay_redirect(original_activity)

    def close_pay_dialog(self):
        """
        关闭支付方式弹窗
        需在 WEBVIEW 上下文中调用，使用 JS 点击关闭按钮
        """
        with allure.step("关闭支付方式弹窗"):
            close_btn = self.find_element(self._PAY_DIALOG_CLOSE, timeout=5)
            self.driver.execute_script("arguments[0].click();", close_btn)
            print("[短信报警] 已关闭支付方式弹窗")
            time.sleep(1)
