"""
通过 Appium 获取当前页面 WebView 内的 DOM 结构
用于获取 WebView 内元素的 CSS 选择器、ID 等属性

用法：
  python scripts/dump_webview_dom.py [输出文件路径]

示例：
  python scripts/dump_webview_dom.py                                # 输出到 .cache/dump_webview.html
  python scripts/dump_webview_dom.py .cache/dump_cloud_storage.html # 输出到指定路径

前置条件：
  - Appium Server 已启动（默认端口 4723）
  - 设备已通过 USB 连接
  - APP 已在包含 WebView 的目标页面
  - chromedriver_114 已解压到项目根目录
"""
import os
import sys
import time
from appium import webdriver
from appium.options.android import UiAutomator2Options

APP_PACKAGE = os.getenv('APP_PACKAGE', 'com.huiyun.care.viewerpro')
DEVICE_UDID = os.getenv('ANDROID_DEVICE_NAME', '6HJDU20410023436')
APPIUM_URL = os.getenv('APPIUM_URL', 'http://localhost:4723')

# chromedriver 路径（相对于项目根目录）
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
CHROMEDRIVER = os.path.join(PROJECT_ROOT, 'chromedriver_114', 'chromedriver.exe')

output_path = sys.argv[1] if len(sys.argv) > 1 else '.cache/dump_webview.html'

# 确保输出目录存在
os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)

print(f"[1] 创建 Appium session...")
options = UiAutomator2Options()
options.platform_name = 'Android'
options.automation_name = 'UiAutomator2'
options.device_name = DEVICE_UDID
options.udid = DEVICE_UDID
options.no_reset = True
options.full_reset = False
options.new_command_timeout = 300
options.auto_grant_permissions = True
options.app_package = APP_PACKAGE
options.set_capability('appium:chromedriverExecutable', CHROMEDRIVER)

driver = webdriver.Remote(APPIUM_URL, options=options)
driver.implicitly_wait(10)
time.sleep(2)

print(f"[2] 获取上下文列表...")
contexts = driver.contexts
print(f"    可用上下文: {contexts}")

webview_context = None
for ctx in contexts:
    if "WEBVIEW" in ctx:
        webview_context = ctx
        break

if webview_context:
    print(f"[3] 切换到 WebView: {webview_context}")
    driver.switch_to.context(webview_context)
    time.sleep(2)

    print(f"[4] 获取 page_source...")
    source = driver.page_source
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(source)
    print(f"    已保存到 {output_path} ({len(source)} 字符)")

    driver.switch_to.context("NATIVE_APP")
else:
    print("[3] 未找到 WEBVIEW 上下文")
    print("    可能原因：页面未包含 WebView 或 WebView 调试未开启")

print(f"[5] 关闭 session...")
driver.quit()
print("完成！")
print(f"    使用 parse_webview.py 解析: python scripts/parse_webview.py {output_path}")
print(f"    使用 search_dom.py 搜索文本: python scripts/search_dom.py {output_path} 关键词")
print(f"    使用 search_dom_class.py 搜索class: python scripts/search_dom_class.py {output_path} 类名")
