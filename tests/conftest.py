"""
pytest fixtures配置
"""
import os
import time
import subprocess
import pytest
import allure
from appium import webdriver
from appium.options.android import UiAutomator2Options


# ─── 设备/APP 常量 ────────────────────────────────────────────────────────────
DEVICE_UDID     = os.getenv('ANDROID_DEVICE_NAME', '6HJDU20410023436')
APP_PACKAGE     = os.getenv('APP_PACKAGE', 'com.huiyun.care.viewerpro')
APP_ACTIVITY    = os.getenv('APP_ACTIVITY', 'com.huiyun.care.viewer.ad.AdvertisingActivity')
APPIUM_URL      = os.getenv('APPIUM_URL', 'http://localhost:4723')


def adb(cmd: str, timeout=20):
    """执行 adb 命令，自动指定设备，返回 stdout 字符串"""
    full = f"adb -s {DEVICE_UDID} {cmd}"
    try:
        result = subprocess.run(
            full, shell=True, capture_output=True,
            text=True, timeout=timeout, encoding="utf-8", errors="replace"
        )
        return (result.stdout or "").strip()
    except Exception as e:
        print(f"[ADB] 命令执行异常: {e}")
        return ""


def prepare_app_state():
    """
    在 Appium session 创建之前，用 ADB 把 APP 拉起并处理隐私弹窗。
    等待 APP 完全进入主界面（跳过广告页），避免 UiAutomator2 在 splash/广告页卡死。
    """
    print("\n[准备] 强制停止 APP...")
    adb(f"shell am force-stop {APP_PACKAGE}")
    time.sleep(2)

    print("[准备] 启动 APP...")
    adb(f"shell am start -n {APP_PACKAGE}/{APP_ACTIVITY}")
    
    # 等待广告页/启动页自动跳过（通常3-5秒）
    print("[准备] 等待 APP 启动页完成...")
    time.sleep(8)

    # 检查并处理隐私弹窗（最多尝试5次）
    for i in range(5):
        adb("shell uiautomator dump --compressed /sdcard/dump.xml")
        time.sleep(1)
        page = adb("shell cat /sdcard/dump.xml")

        if not page:
            print(f"[准备] 无法获取页面（第{i+1}次），等待...")
            time.sleep(2)
            continue

        if "欢迎使用牵心" in page or "同意并继续" in page or "agree_tv" in page:
            print(f"[准备] 检测到隐私弹窗，点击同意 (第{i+1}次)...")
            adb("shell input tap 540 1380")
            time.sleep(4)
        elif "device_layout" in page or "device_list_rv" in page:
            print("[准备] APP 已在首页，就绪！")
            break
        elif "account_et" in page:
            print("[准备] APP 在登录页，就绪！")
            break
        else:
            print(f"[准备] 等待 APP 加载（第{i+1}次）...")
            time.sleep(2)

    print("[准备] 准备完毕，创建 Appium session...")
    time.sleep(2)


def pytest_addoption(parser):
    """添加命令行参数"""
    parser.addoption("--platform", action="store", default="android", help="平台: android/ios")
    parser.addoption("--env",      action="store", default="test",    help="环境: dev/test/prod")


@pytest.fixture(scope="session")
def platform(request):
    return request.config.getoption("--platform")


@pytest.fixture(scope="session")
def env(request):
    return request.config.getoption("--env")


@pytest.fixture(scope="session")
def driver(request, platform):
    """
    会话级 driver：整个测试会话只创建一次，不重启 APP。
    启动前先用 ADB 处理隐私弹窗，确保 APP 处于可操作状态。
    """
    # Step 1: ADB 预处理，确保 APP 已启动且无弹窗
    prepare_app_state()

    # Step 2: 创建 Appium session
    # 关键：不设置 app_package/app_activity，避免 Appium 重启 APP
    # no_reset=True + 无 app 参数 = 只接管当前运行的 APP，不做任何重启
    options = UiAutomator2Options()
    options.platform_name          = 'Android'
    options.automation_name        = 'UiAutomator2'
    options.device_name            = DEVICE_UDID
    options.udid                   = DEVICE_UDID
    options.no_reset               = True
    options.full_reset             = False
    options.new_command_timeout    = 300
    options.auto_grant_permissions = True
    options.unicode_keyboard       = True
    options.reset_keyboard         = True
    # 告知 Appium 当前APP包名（用于连接，不用于启动）
    options.app_package            = APP_PACKAGE
    # 指定匹配 Chrome 114 的 chromedriver 路径（用于 WebView 自动化）
    options.set_capability('appium:chromedriverExecutable',
        r'D:\ThirdProject\ZDX\carecampro\20260325153437\app-automation\chromedriver_114\chromedriver.exe')

    driver = webdriver.Remote(APPIUM_URL, options=options)
    driver.implicitly_wait(10)
    
    # 等待 UiAutomator2 服务稳定
    time.sleep(3)
    print("[Session] Appium session 创建成功，UiAutomator2 就绪")

    yield driver

    # 测试结束后截图
    try:
        if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
            allure.attach(driver.get_screenshot_as_png(), "失败截图", allure.attachment_type.PNG)
    except Exception:
        pass
    finally:
        driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


def pytest_configure(config):
    os.makedirs("reports/screenshots",    exist_ok=True)
    os.makedirs("reports/allure-results", exist_ok=True)
