"""
全局配置设置
"""
import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).parent.parent

# 报告目录
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
ALLURE_RESULTS_DIR = REPORTS_DIR / "allure-results"

# 数据目录
DATA_DIR = BASE_DIR / "data"

# 日志目录
LOGS_DIR = BASE_DIR / "logs"

# 确保目录存在
for dir_path in [REPORTS_DIR, SCREENSHOTS_DIR, ALLURE_RESULTS_DIR, DATA_DIR, LOGS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)


class Settings:
    """应用配置"""
    
    # Appium配置
    APPIUM_URL = os.getenv("APPIUM_URL", "http://localhost:4723")
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "15"))
    
    # Android配置（牵心Pro - Google Pixel 8a · Android 16）
    ANDROID_DEVICE_NAME = os.getenv("ANDROID_DEVICE_NAME", "45141JEKB06370")
    ANDROID_PLATFORM_VERSION = os.getenv("ANDROID_PLATFORM_VERSION", "16")
    ANDROID_APP_PACKAGE = os.getenv("ANDROID_APP_PACKAGE", "com.huiyun.care.viewerpro")
    ANDROID_APP_ACTIVITY = os.getenv("ANDROID_APP_ACTIVITY", "com.huiyun.care.viewer.ad.AdvertisingActivity")
    
    # iOS配置
    IOS_DEVICE_NAME = os.getenv("IOS_DEVICE_NAME", "iPhone")
    IOS_PLATFORM_VERSION = os.getenv("IOS_PLATFORM_VERSION", "")
    IOS_BUNDLE_ID = os.getenv("IOS_BUNDLE_ID", "")
    IOS_UDID = os.getenv("IOS_UDID", "")
    
    # APP路径
    APP_PATH = os.getenv("APP_PATH", "")
    
    # 测试配置
    RETRY_COUNT = int(os.getenv("RETRY_COUNT", "1"))
    SCREENSHOT_ON_FAILURE = os.getenv("SCREENSHOT_ON_FAILURE", "true").lower() == "true"
    
    # 环境
    ENV = os.getenv("TEST_ENV", "test")


# 实例化配置
settings = Settings()
