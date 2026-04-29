"""
基础页面类 - 封装通用操作
所有页面对象的基类
"""
import time
import allure
from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class BasePage:
    """基础页面类"""
    
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.default_timeout = 10
        self.wait = WebDriverWait(driver, self.default_timeout)
    
    # ==================== 元素查找 ====================
    
    def find_element(self, locator: tuple, timeout: int = None):
        """
        显式等待查找元素
        :param locator: 元素定位元组 (By.XXX, "value")
        :param timeout: 超时时间（秒）
        :return: WebElement
        """
        timeout = timeout or self.default_timeout
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            raise TimeoutException(f"元素未找到: {locator}")
    
    def find_elements(self, locator: tuple, timeout: int = None):
        """
        查找多个元素
        :param locator: 元素定位元组
        :param timeout: 超时时间
        :return: WebElement列表
        """
        timeout = timeout or self.default_timeout
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(locator)
            )
        except TimeoutException:
            return []
    
    def wait_for_element_visible(self, locator: tuple, timeout: int = None):
        """等待元素可见"""
        timeout = timeout or self.default_timeout
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def wait_for_element_clickable(self, locator: tuple, timeout: int = None):
        """等待元素可点击"""
        timeout = timeout or self.default_timeout
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def is_element_present(self, locator: tuple, timeout: int = 3) -> bool:
        """判断元素是否存在"""
        try:
            self.find_element(locator, timeout)
            return True
        except TimeoutException:
            return False
    
    # ==================== 元素操作 ====================
    
    def click(self, locator: tuple, timeout: int = None):
        """
        点击元素
        :param locator: 元素定位
        :param timeout: 超时时间
        """
        with allure.step(f"点击元素: {locator}"):
            element = self.wait_for_element_clickable(locator, timeout)
            element.click()
    
    def send_keys(self, locator: tuple, text: str, timeout: int = None):
        """
        输入文本
        :param locator: 元素定位
        :param text: 输入文本
        :param timeout: 超时时间
        """
        with allure.step(f"输入文本: {text}"):
            element = self.find_element(locator, timeout)
            element.clear()
            element.send_keys(text)
    
    def get_text(self, locator: tuple, timeout: int = None) -> str:
        """
        获取元素文本
        :param locator: 元素定位
        :param timeout: 超时时间
        :return: 元素文本
        """
        element = self.find_element(locator, timeout)
        return element.text
    
    def get_attribute(self, locator: tuple, attribute: str, timeout: int = None) -> str:
        """
        获取元素属性
        :param locator: 元素定位
        :param attribute: 属性名
        :param timeout: 超时时间
        :return: 属性值
        """
        element = self.find_element(locator, timeout)
        return element.get_attribute(attribute)
    
    def clear(self, locator: tuple, timeout: int = None):
        """清空输入框"""
        element = self.find_element(locator, timeout)
        element.clear()
    
    # ==================== 手势操作 ====================
    
    def swipe(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: int = 500):
        """
        滑动操作
        :param start_x: 起始X坐标
        :param start_y: 起始Y坐标
        :param end_x: 结束X坐标
        :param end_y: 结束Y坐标
        :param duration: 持续时间（毫秒）
        """
        with allure.step(f"滑动: ({start_x}, {start_y}) -> ({end_x}, {end_y})"):
            self.driver.swipe(start_x, start_y, end_x, end_y, duration)
    
    def swipe_up(self, duration: int = 500):
        """向上滑动"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = size['height'] * 0.8
        end_y = size['height'] * 0.2
        self.swipe(start_x, start_y, start_x, end_y, duration)
    
    def swipe_down(self, duration: int = 500):
        """向下滑动"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = size['height'] * 0.2
        end_y = size['height'] * 0.8
        self.swipe(start_x, start_y, start_x, end_y, duration)
    
    def swipe_left(self, duration: int = 500):
        """向左滑动"""
        size = self.driver.get_window_size()
        start_x = size['width'] * 0.8
        end_x = size['width'] * 0.2
        start_y = size['height'] // 2
        self.swipe(start_x, start_y, end_x, start_y, duration)
    
    def swipe_right(self, duration: int = 500):
        """向右滑动"""
        size = self.driver.get_window_size()
        start_x = size['width'] * 0.2
        end_x = size['width'] * 0.8
        start_y = size['height'] // 2
        self.swipe(start_x, start_y, end_x, start_y, duration)
    
    def tap(self, x: int, y: int):
        """点击坐标"""
        with allure.step(f"点击坐标: ({x}, {y})"):
            self.driver.tap([(x, y)])
    
    def long_press(self, locator: tuple, duration: int = 1000):
        """
        长按元素
        :param locator: 元素定位
        :param duration: 持续时间（毫秒）
        """
        from appium.webdriver.common.touch_action import TouchAction
        element = self.find_element(locator)
        TouchAction(self.driver).long_press(element, duration=duration).release().perform()
    
    # ==================== 截图与日志 ====================
    
    def take_screenshot(self, name: str = None) -> str:
        """
        截图
        :param name: 截图文件名
        :return: 截图文件路径
        """
        if name is None:
            name = f"screenshot_{int(time.time())}"
        
        filepath = f"reports/screenshots/{name}.png"
        self.driver.save_screenshot(filepath)
        
        # 附加到Allure报告
        allure.attach.file(filepath, name, allure.attachment_type.PNG)
        return filepath
    
    def attach_page_source(self, name: str = "page_source"):
        """附加页面源码到报告"""
        allure.attach(self.driver.page_source, name, allure.attachment_type.XML)
    
    # ==================== 系统操作 ====================
    
    def press_keycode(self, keycode: int):
        """按下系统按键（Android）"""
        self.driver.press_keycode(keycode)
    
    def hide_keyboard(self):
        """隐藏键盘"""
        try:
            self.driver.hide_keyboard()
        except:
            pass
    
    def get_device_time(self) -> str:
        """获取设备时间"""
        return self.driver.device_time
    
    def background_app(self, seconds: int):
        """将APP置于后台"""
        self.driver.background_app(seconds)
    
    def reset_app(self):
        """重置APP"""
        self.driver.reset()
    
    def close_app(self):
        """关闭APP"""
        self.driver.close_app()
    
    def launch_app(self):
        """启动APP"""
        self.driver.launch_app()
    
    def terminate_app(self, bundle_id: str):
        """终止APP（iOS）"""
        self.driver.terminate_app(bundle_id)
    
    def activate_app(self, bundle_id: str):
        """激活APP（iOS）"""
        self.driver.activate_app(bundle_id)
    
    # ==================== 弹窗处理 ====================
    
    def accept_alert(self):
        """接受弹窗（iOS）"""
        try:
            self.driver.switch_to.alert.accept()
        except:
            pass
    
    def dismiss_alert(self):
        """取消弹窗（iOS）"""
        try:
            self.driver.switch_to.alert.dismiss()
        except:
            pass
    
    def get_alert_text(self) -> str:
        """获取弹窗文本"""
        try:
            return self.driver.switch_to.alert.text
        except:
            return ""
    
    def handle_permission_popup(self, allow: bool = True):
        """
        处理权限弹窗（Android）
        :param allow: 是否允许
        """
        try:
            if allow:
                allow_btn = (AppiumBy.ID, "com.android.packageinstaller:id/permission_allow_button")
            else:
                allow_btn = (AppiumBy.ID, "com.android.packageinstaller:id/permission_deny_button")
            
            if self.is_element_present(allow_btn, timeout=2):
                self.click(allow_btn)
        except:
            pass
