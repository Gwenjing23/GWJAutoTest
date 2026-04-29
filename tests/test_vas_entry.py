"""
增值服务入口可达性测试
验证从首页金刚区、首页设备卡片、我的页面三个维度进入增值服务页面的可达性
每个测试前通过 ADB 重启 APP 确保干净状态（避免 Chromedriver 会话残留）

入口清单：
- 首页金刚区（4 个）：智能报警→AI智能服务、终身云存储→云存储、离线监测→离线监测、去广告→去广告服务
- 首页设备卡片（1 个）：cloudIv 云存按钮→云存储服务
- 我的页面（3 个）：流量充值→流量充值、短信报警→短信报警、云存储→云存储服务
"""
import time
import subprocess
import pytest
import allure
from pages.home_page import HomePage
from pages.me_page import MePage
from pages.vas_base_page import VASBasePage


# ==================== 常量 ====================

APP_PACKAGE = "com.huiyun.care.viewerpro"
APP_ACTIVITY = "com.huiyun.care.viewer.ad.AdvertisingActivity"


# ==================== 参数化数据 ====================

# 首页金刚区入口：(服务名称, 页面标题关键词)
HOME_SERVICES = [
    ("智能报警", "AI智能服务"),
    ("终身云存储", "云存储"),
    ("离线监测", "离线监测"),
    ("去广告", "去广告服务"),
]

# 我的页面入口：(服务名称, 点击方法名, 页面标题关键词)
ME_SERVICES = [
    ("流量充值", "click_service_traffic", "流量充值"),
    ("短信报警", "click_service_sms", "短信报警"),
    ("云存储", "click_service_cloud", "云存储服务"),
]


# ==================== 工具函数 ====================

def _restart_app(driver):
    """通过 ADB 重启 APP 确保干净状态"""
    udid = driver.capabilities.get('udid', '')
    subprocess.run(
        f"adb -s {udid} shell am force-stop {APP_PACKAGE}",
        shell=True, capture_output=True, text=True, timeout=10
    )
    time.sleep(2)
    subprocess.run(
        f"adb -s {udid} shell am start -n {APP_PACKAGE}/{APP_ACTIVITY}",
        shell=True, capture_output=True, text=True, timeout=10
    )
    time.sleep(8)


# ==================== 首页金刚区入口测试 ====================

@allure.feature("增值服务")
@allure.story("入口可达性")
class TestVASHomeEntry:
    """首页金刚区入口可达性测试"""

    @allure.title("首页金刚区入口 - {service_name} → {expected_title}")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.parametrize(
        "service_name, expected_title",
        HOME_SERVICES,
        ids=["智能报警", "终身云存储", "离线监测", "去广告"],
    )
    def test_home_service_entry(self, driver, service_name, expected_title):
        """
        首页金刚区入口可达性：重启 APP → 点击金刚区入口 → 验证页面标题 → 返回首页
        # Feature: value-added-services-test, Property 1: 首页金刚区入口可达性
        """
        home_page = HomePage(driver)
        vas_page = VASBasePage(driver, page_name=service_name)

        with allure.step("重启 APP 确保干净状态"):
            _restart_app(driver)

        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页未加载成功"

        with allure.step(f"点击金刚区「{service_name}」入口"):
            home_page.click_service_by_name(service_name)
            time.sleep(3)

        with allure.step(f"验证页面标题包含「{expected_title}」"):
            assert vas_page.is_page_loaded(), f"{service_name}页面未加载成功"
            title = vas_page.get_title()
            assert expected_title in title, (
                f"页面标题不匹配，期望包含「{expected_title}」，实际为「{title}」"
            )

        with allure.step("返回首页"):
            assert vas_page.go_home(), "返回首页失败"


# ==================== 首页设备卡片入口测试 ====================

@allure.feature("增值服务")
@allure.story("入口可达性")
class TestVASDeviceCardEntry:
    """首页设备卡片入口可达性测试"""

    @allure.title("首页设备卡片 - cloudIv 云存按钮 → 云存储服务")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    def test_device_card_cloud_entry(self, driver):
        """
        首页设备卡片云存按钮可达性：重启 APP → 点击 cloudIv → 验证标题含"云存储" → 返回首页
        # Feature: value-added-services-test, Property 1: 首页金刚区入口可达性
        """
        home_page = HomePage(driver)
        vas_page = VASBasePage(driver, page_name="设备云存储")

        with allure.step("重启 APP 确保干净状态"):
            _restart_app(driver)

        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页未加载成功"

        with allure.step("点击设备卡片 cloudIv 云存按钮"):
            home_page.click_device_cloud()
            time.sleep(3)

        with allure.step("验证页面标题包含「云存储」"):
            assert vas_page.is_page_loaded(), "云存储服务页面未加载成功"
            title = vas_page.get_title()
            assert "云存储" in title, (
                f"页面标题不匹配，期望包含「云存储」，实际为「{title}」"
            )

        with allure.step("返回首页"):
            assert vas_page.go_home(), "返回首页失败"


# ==================== 我的页面入口测试 ====================

@allure.feature("增值服务")
@allure.story("入口可达性")
class TestVASMeEntry:
    """我的页面入口可达性测试"""

    @allure.title("我的页面入口 - {service_name} → {expected_title}")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.parametrize(
        "service_name, click_method, expected_title",
        ME_SERVICES,
        ids=["流量充值", "短信报警", "云存储"],
    )
    def test_me_service_entry(self, driver, service_name, click_method, expected_title):
        """
        我的页面入口可达性：重启 APP → 切换到我的页面 → 点击入口 → 验证标题 → 返回首页
        # Feature: value-added-services-test, Property 8: 测试隔离性——返回入口页面
        """
        home_page = HomePage(driver)
        me_page = MePage(driver)
        vas_page = VASBasePage(driver, page_name=service_name)

        with allure.step("重启 APP 确保干净状态"):
            _restart_app(driver)

        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页未加载成功"

        with allure.step("切换到我的页面"):
            home_page.switch_to_me_tab()
            assert me_page.wait_for_me_page(), "我的页面未加载成功"

        with allure.step(f"点击「{service_name}」入口"):
            getattr(me_page, click_method)()
            time.sleep(3)

        with allure.step(f"验证页面标题包含「{expected_title}」"):
            assert vas_page.is_page_loaded(), f"{service_name}页面未加载成功"
            title = vas_page.get_title()
            assert expected_title in title, (
                f"页面标题不匹配，期望包含「{expected_title}」，实际为「{title}」"
            )

        with allure.step("返回首页"):
            assert vas_page.go_home(), "返回首页失败"
