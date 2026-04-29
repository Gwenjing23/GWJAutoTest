"""
驱动工厂 - 管理WebDriver的创建和配置
"""
import os
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions


class DriverFactory:
    """驱动工厂类"""
    
    @staticmethod
    def get_android_capabilities():
        """获取Android默认配置"""
        options = UiAutomator2Options()
        options.platform_name = 'Android'
        options.automation_name = 'UiAutomator2'
        # 优先使用环境变量，默认绑定真机 45141JEKB06370（Pixel 8a · Android 16）
        options.device_name = os.getenv('ANDROID_DEVICE_NAME', '45141JEKB06370')
        options.udid = os.getenv('ANDROID_DEVICE_NAME', '45141JEKB06370')
        options.platform_version = os.getenv('ANDROID_PLATFORM_VERSION', '16')
        options.app_package = os.getenv('APP_PACKAGE', 'com.huiyun.care.viewerpro')
        options.app_activity = os.getenv('APP_ACTIVITY', 'com.huiyun.care.viewer.ad.AdvertisingActivity')
        # no_reset=False：每次测试用例启动时重新拉起Activity，确保从登录页开始
        options.no_reset = False
        options.full_reset = False
        options.new_command_timeout = 300
        options.auto_grant_permissions = True
        options.unicode_keyboard = True
        options.reset_keyboard = True
        
        # 如果指定了APP路径
        app_path = os.getenv('APP_PATH')
        if app_path:
            options.app = app_path
            
        return options
    
    @staticmethod
    def get_ios_capabilities():
        """获取iOS默认配置"""
        options = XCUITestOptions()
        options.platform_name = 'iOS'
        options.automation_name = 'XCUITest'
        options.device_name = os.getenv('IOS_DEVICE_NAME', 'iPhone')
        options.platform_version = os.getenv('IOS_VERSION', '15.0')
        options.bundle_id = os.getenv('BUNDLE_ID', 'com.example.app')
        options.no_reset = False
        options.full_reset = False
        options.new_command_timeout = 300
        options.auto_accept_alerts = True
        
        # 如果指定了APP路径
        app_path = os.getenv('APP_PATH')
        if app_path:
            options.app = app_path
            
        return options
    
    @classmethod
    def get_driver(cls, platform: str = 'android', appium_url: str = None):
        """
        创建WebDriver实例
        :param platform: 平台类型 ('android' 或 'ios')
        :param appium_url: Appium服务器地址
        :return: WebDriver实例
        """
        appium_url = appium_url or os.getenv('APPIUM_URL', 'http://localhost:4723')
        
        if platform.lower() == 'android':
            options = cls.get_android_capabilities()
        elif platform.lower() == 'ios':
            options = cls.get_ios_capabilities()
        else:
            raise ValueError(f"不支持的平台: {platform}")
        
        driver = webdriver.Remote(appium_url, options=options)
        driver.implicitly_wait(10)
        return driver
    
    @classmethod
    def get_driver_with_options(cls, options, appium_url: str = None):
        """
        使用自定义选项创建WebDriver
        :param options: AppiumOptions实例
        :param appium_url: Appium服务器地址
        :return: WebDriver实例
        """
        appium_url = appium_url or os.getenv('APPIUM_URL', 'http://localhost:4723')
        driver = webdriver.Remote(appium_url, options=options)
        driver.implicitly_wait(10)
        return driver
