"""
离线监测模块自动化测试用例
入口：首页金刚区「离线监测」
完整流程：从首页进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
→ 验证套餐列表和弹窗 → 勾选协议 → 立即开通 → 支付跳转 → 返回首页
"""
import time
import subprocess
import pytest
import allure
from pages.home_page import HomePage
from pages.offline_monitor_page import OfflineMonitorPage


def _restart_app(driver):
    """通过 ADB 重启 APP 确保干净状态（避免 Chromedriver 会话残留）"""
    udid = driver.capabilities.get('udid', '6HJDU20410023436')
    subprocess.run(
        f"adb -s {udid} shell am force-stop com.huiyun.care.viewerpro",
        shell=True, capture_output=True, text=True, timeout=10
    )
    time.sleep(2)
    subprocess.run(
        f"adb -s {udid} shell am start -n com.huiyun.care.viewerpro/com.huiyun.care.viewer.ad.AdvertisingActivity",
        shell=True, capture_output=True, text=True, timeout=10
    )
    time.sleep(8)


@allure.feature("增值服务")
@allure.story("离线监测")
class TestOfflineMonitor:
    """离线监测测试类"""

    @allure.title("离线监测 - 支付宝支付全流程验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    def test_offline_monitor_alipay(self, driver):
        """
        完整流程：从首页金刚区进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
        → 验证套餐列表和弹窗 → 勾选协议 → 立即开通 → 支付宝跳转 → 返回首页
        # Feature: value-added-services-test, Property 2: WebView 页面加载验证
        # Feature: value-added-services-test, Property 5: 支付跳转与返回验证
        """
        home_page = HomePage(driver)
        page = OfflineMonitorPage(driver)

        with allure.step("重启 APP 确保干净状态"):
            _restart_app(driver)

        with allure.step("从首页金刚区进入离线监测页面"):
            home_page.wait_for_home_page()
            home_page.click_service_by_name("离线监测")
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert page.is_page_loaded(), "离线监测页面未加载成功"
            title = page.get_title()
            assert "离线监测" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            page.switch_to_webview(page_name="离线监测")
            page.wait_loading_disappear()

        with allure.step("验证套餐列表和弹窗"):
            assert page.is_package_list_visible(), "套餐列表不可见"
            assert page.is_popup_displayed(), "弹窗未弹出"

        with allure.step("支付宝支付全流程（勾选协议 → 立即开通 → 支付跳转）"):
            result = page.click_confirm_pay(method="alipay")
            assert result, "支付宝支付跳转失败"

        with allure.step("返回首页"):
            assert page.go_home(), "返回首页失败"
