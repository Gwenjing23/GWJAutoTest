"""
增值服务页面基类
封装 WebView 上下文切换、支付跳转验证、通用页面操作和弹窗处理等方法
所有增值服务子模块页面对象继承此基类
"""
import time
import pytest
import allure
from appium.webdriver.common.appiumby import AppiumBy
from utils.base_page import BasePage


class VASBasePage(BasePage):
    """
    增值服务页面基类
    继承 BasePage，封装 WebView 上下文切换、支付跳转验证、
    通用页面操作（加载检测、标题获取、返回）和弹窗操作等方法
    """

    # ==================== 通用定位器 ====================

    # 返回按钮（通过 ADB uiautomator dump 获取的真实定位器）
    _BACK_BUTTON = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/back_btn")

    # 页面标题（通过 ADB uiautomator dump 获取的真实定位器）
    _PAGE_TITLE = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/title_content")

    # ==================== 常量 ====================

    # APP 包名
    _APP_PACKAGE = "com.huiyun.care.viewerpro"

    # 原生上下文名称
    _NATIVE_CONTEXT = "NATIVE_APP"

    def __init__(self, driver, page_name="增值服务页面"):
        """
        初始化增值服务基类
        :param driver: Appium WebDriver 实例
        :param page_name: 页面名称，用于日志和错误提示
        """
        super().__init__(driver)
        self.page_name = page_name

    # ==================== WebView 上下文切换方法 ====================

    def get_contexts(self) -> list:
        """
        获取当前可用的上下文列表
        用于调试和验证 WebView 是否已加载
        :return: 上下文列表，如 ['NATIVE_APP', 'WEBVIEW_com.huiyun.care.viewerpro']
        """
        return self.driver.contexts

    def switch_to_webview(self, page_name=None, timeout=10) -> bool:
        """
        切换到 WEBVIEW 上下文
        遍历 driver.contexts，切换到第一个 WEBVIEW 上下文
        若超时未找到 WEBVIEW，打印当前页面名称和可用上下文列表，
        调用 pytest.skip() 跳过测试（而非直接失败）
        :param page_name: 页面名称，用于错误提示，默认使用实例的 page_name
        :param timeout: 超时时间（秒），默认 10 秒
        :return: 切换成功返回 True
        """
        name = page_name or self.page_name
        end_time = time.time() + timeout

        # 先确保在 NATIVE 上下文，让 Appium 重新建立 Chromedriver 连接
        try:
            self.driver.switch_to.context(self._NATIVE_CONTEXT)
        except Exception:
            pass

        while time.time() < end_time:
            contexts = self.get_contexts()
            for context in contexts:
                if "WEBVIEW" in context:
                    self.driver.switch_to.context(context)
                    print(f"[WebView] 已切换到上下文: {context}")
                    return True
            time.sleep(1)

        # 超时未找到 WEBVIEW 上下文
        contexts = self.get_contexts()
        print(f"[WebView] {name} 获取不到 WEBVIEW 上下文")
        print(f"[WebView] 当前可用上下文列表: {contexts}")
        pytest.skip(
            f"{name} 获取不到 WEBVIEW 上下文，需修改 Android 代码开启 WebView 调试"
        )

    def switch_to_native(self):
        """
        切换回 NATIVE_APP 原生上下文
        操作原生控件（如返回按钮、系统按键）前必须先切换到原生上下文
        """
        self.driver.switch_to.context(self._NATIVE_CONTEXT)
        print(f"[WebView] 已切换到原生上下文: {self._NATIVE_CONTEXT}")

    # ==================== 支付跳转验证方法 ====================

    # 支付宝：内嵌 SDK，包名不变，Activity 变化（如 com.alipay.sdk.app.H5PayActivity）
    _ALIPAY_ACTIVITY_KEYWORDS = ["alipay", "H5PayActivity"]

    # 微信：跳转到微信 APP，包名变化为 com.tencent.mm
    _WECHAT_PACKAGE = "com.tencent.mm"

    def _wait_alipay_redirect(self, original_activity: str) -> bool:
        """
        等待支付宝支付跳转并返回
        支付宝 SDK 内嵌在 APP 中，包名不变但 Activity 会变化
        :param original_activity: 跳转前的 Activity
        :return: 跳转并返回成功返回 True
        """
        with allure.step("等待跳转到支付宝支付页面（检测 Activity 变化）"):
            redirected = False
            for i in range(15):
                time.sleep(1)
                current_activity = self.driver.current_activity
                if current_activity != original_activity:
                    for kw in self._ALIPAY_ACTIVITY_KEYWORDS:
                        if kw.lower() in current_activity.lower():
                            print(f"[支付验证-支付宝] 已跳转: {current_activity}")
                            redirected = True
                            break
                    if redirected:
                        break
                    print(f"[支付验证-支付宝] Activity 变化但非支付宝: {current_activity}")

            if not redirected:
                print(f"[支付验证-支付宝] 未检测到跳转，当前 Activity: {self.driver.current_activity}")
                return False

        with allure.step("在支付宝页面等待 3 秒"):
            time.sleep(3)

        with allure.step("按返回键返回"):
            for attempt in range(3):
                self.driver.press_keycode(4)
                time.sleep(2)
                current_activity = self.driver.current_activity
                # Activity 恢复为非支付宝页面即成功
                is_alipay = any(kw.lower() in current_activity.lower() for kw in self._ALIPAY_ACTIVITY_KEYWORDS)
                if not is_alipay:
                    print(f"[支付验证-支付宝] 已返回: {current_activity}")
                    return True
                print(f"[支付验证-支付宝] 第 {attempt + 1} 次返回，Activity: {current_activity}")

            return False

    def _wait_wechat_redirect(self) -> bool:
        """
        等待微信支付跳转并返回
        微信支付会跳转到微信 APP，包名变为 com.tencent.mm
        :return: 跳转并返回成功返回 True
        """
        with allure.step("等待跳转到微信支付（检测包名变化）"):
            redirected = False
            for i in range(15):
                time.sleep(1)
                current_package = self.driver.current_package
                if current_package == self._WECHAT_PACKAGE:
                    print(f"[支付验证-微信] 已跳转到微信: {current_package}")
                    redirected = True
                    break
                if current_package != self._APP_PACKAGE:
                    print(f"[支付验证-微信] 包名变化: {current_package}")
                    redirected = True
                    break

            if not redirected:
                print(f"[支付验证-微信] 未检测到跳转，当前包名: {self.driver.current_package}")
                return False

        with allure.step("在微信支付页面等待 3 秒"):
            time.sleep(3)

        with allure.step("强制关闭微信并返回原 APP"):
            import subprocess
            device_udid = self.driver.capabilities.get('udid', '')
            # 强制停止微信
            cmd = f"adb -s {device_udid} shell am force-stop {self._WECHAT_PACKAGE}"
            subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
            print("[支付验证-微信] 已强制关闭微信")
            time.sleep(2)

            # 杀掉微信后可能回到桌面，需要重新拉起原 APP
            current_package = self.driver.current_package
            if current_package != self._APP_PACKAGE:
                print(f"[支付验证-微信] 当前在 {current_package}，重新拉起原 APP")
                cmd = f"adb -s {device_udid} shell am start -n {self._APP_PACKAGE}/com.huiyun.care.viewer.main.CareMainActivity"
                subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
                time.sleep(5)

            # 确保在原生上下文
            try:
                self.driver.switch_to.context(self._NATIVE_CONTEXT)
            except Exception:
                pass

            print(f"[支付验证-微信] 跳转验证通过，当前包名: {self.driver.current_package}")
            return True

    def verify_payment_redirect(self, pay_button_locator, method="alipay") -> bool:
        """
        验证支付跳转功能（通用方法）
        点击支付按钮后，根据支付方式检测跳转：
        - 支付宝：检测 Activity 变化（内嵌 SDK，包名不变）
        - 微信：检测包名变化（跳转到微信 APP）
        :param pay_button_locator: 支付按钮定位器元组
        :param method: 支付方式，"alipay" 或 "wechat"
        :return: 支付跳转并返回成功返回 True
        """
        with allure.step("记录当前状态"):
            original_activity = self.driver.current_activity
            print(f"[支付验证] 当前 Activity: {original_activity}")

        with allure.step("点击支付按钮"):
            self.click(pay_button_locator)

        if method == "wechat":
            return self._wait_wechat_redirect()
        else:
            return self._wait_alipay_redirect(original_activity)

    # ==================== 通用页面操作方法 ====================

    def is_page_loaded(self, timeout=10) -> bool:
        """
        检测页面是否加载完成
        通过检查页面标题元素是否存在来判断
        :param timeout: 超时时间（秒），默认 10 秒
        :return: 页面加载完成返回 True，否则返回 False
        """
        return self.is_element_present(self._PAGE_TITLE, timeout=timeout)

    def get_title(self) -> str:
        """
        获取页面标题文本
        :return: 页面标题文本字符串
        """
        return self.get_text(self._PAGE_TITLE)

    def click_back(self):
        """
        点击返回按钮
        先切换到 NATIVE_APP 上下文，再点击原生返回按钮
        """
        with allure.step(f"点击返回按钮（{self.page_name}）"):
            self.switch_to_native()
            self.click(self._BACK_BUTTON)

    def go_home(self):
        """
        通过 ADB 直接跳转到首页 Activity 并验证
        用于测试结束后快速返回首页，避免多次按返回键的不稳定性
        :return: 是否成功回到首页
        """
        import subprocess
        with allure.step("通过 ADB 跳转到首页"):
            device_udid = self.driver.capabilities.get('udid', '')
            # 强制停止 APP 再重新启动（彻底清理 Chromedriver 会话）
            subprocess.run(
                f"adb -s {device_udid} shell am force-stop {self._APP_PACKAGE}",
                shell=True, capture_output=True, text=True, timeout=10
            )
            time.sleep(2)
            subprocess.run(
                f"adb -s {device_udid} shell am start -n "
                f"{self._APP_PACKAGE}/com.huiyun.care.viewer.ad.AdvertisingActivity",
                shell=True, capture_output=True, text=True, timeout=10
            )
            time.sleep(8)
            # 切换到原生上下文
            try:
                self.driver.switch_to.context(self._NATIVE_CONTEXT)
            except Exception:
                pass
            # 验证 Appium 连接正常
            try:
                current = self.driver.current_activity
            except Exception:
                time.sleep(3)
                current = self.driver.current_activity
            is_home = "CareMainActivity" in current
            print(f"[{self.page_name}] 已跳转到首页，Activity: {current}, 成功: {is_home}")
            return is_home

    # ==================== 弹窗操作方法 ====================

    def wait_loading_disappear(self, timeout=10):
        """
        等待 loading 弹窗消失
        WebView 页面加载时会显示 van-toast loading 弹窗，
        需等待其消失后再操作页面元素
        先固定等待 5 秒，再轮询检测 loading 是否消失
        需在 WEBVIEW 上下文中调用
        :param timeout: 轮询超时时间（秒），默认 10 秒
        """
        from selenium.webdriver.common.by import By
        loading_locator = (By.CSS_SELECTOR, ".van-toast--loading")

        with allure.step("等待 loading 弹窗消失"):
            # 先固定等待 5 秒
            time.sleep(5)
            # 再轮询检测 loading 是否消失
            end_time = time.time() + timeout
            while time.time() < end_time:
                try:
                    el = self.find_element(loading_locator, timeout=1)
                    if not el.is_displayed():
                        print(f"[{self.page_name}] loading 已消失")
                        return
                except Exception:
                    print(f"[{self.page_name}] loading 已消失（元素不存在）")
                    return
                time.sleep(1)
            print(f"[{self.page_name}] loading 超时未消失，继续执行")

    def is_dialog_displayed(self, dialog_locator, timeout=5) -> bool:
        """
        检测弹窗是否显示
        :param dialog_locator: 弹窗定位器元组，如 (AppiumBy.ID, "xxx")
        :param timeout: 超时时间（秒），默认 5 秒
        :return: 弹窗显示返回 True，否则返回 False
        """
        return self.is_element_present(dialog_locator, timeout=timeout)

    def close_dialog(self, close_locator):
        """
        关闭弹窗
        :param close_locator: 弹窗关闭按钮定位器元组，如 (AppiumBy.ID, "xxx")
        """
        with allure.step("关闭弹窗"):
            self.click(close_locator)
