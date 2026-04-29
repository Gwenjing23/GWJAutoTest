"""
流量充值模块自动化测试用例
入口：我的页面「流量充值」
完整流程：进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
→ 选择在线设备 → 验证套餐列表 → 选择支付方式 → 立即支付 → 支付跳转验证 → 返回首页
"""
import time
import subprocess
import pytest
import allure
from pages.home_page import HomePage
from pages.me_page import MePage
from pages.traffic_recharge_page import TrafficRechargePage


@allure.feature("增值服务")
@allure.story("流量充值")
class TestTrafficRecharge:
    """流量充值测试类"""

    @allure.title("流量充值 - 支付宝支付全流程验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    def test_traffic_recharge_alipay(self, driver):
        """
        完整流程：从我的页面进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
        → 选择在线设备 → 验证套餐列表 → 选择支付宝 → 立即支付 → 跳转支付宝 → 返回首页
        """
        import subprocess
        home_page = HomePage(driver)
        me_page = MePage(driver)
        traffic_page = TrafficRechargePage(driver)

        with allure.step("重启 APP 确保干净状态"):
            udid = driver.capabilities.get('udid', '6HJDU20410023436')
            subprocess.run(f"adb -s {udid} shell am force-stop com.huiyun.care.viewerpro",
                           shell=True, capture_output=True, text=True, timeout=10)
            time.sleep(2)
            subprocess.run(f"adb -s {udid} shell am start -n com.huiyun.care.viewerpro/com.huiyun.care.viewer.ad.AdvertisingActivity",
                           shell=True, capture_output=True, text=True, timeout=10)
            time.sleep(8)

        with allure.step("从首页进入我的页面"):
            home_page.wait_for_home_page()
            home_page.switch_to_me_tab()
            me_page.wait_for_me_page()

        with allure.step("点击流量充值入口"):
            me_page.click_service_traffic()
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert traffic_page.is_page_loaded(), "流量充值页面未加载成功"
            title = traffic_page.get_title()
            assert "流量充值" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            traffic_page.switch_to_webview(page_name="流量充值")
            traffic_page.wait_loading_disappear()

        with allure.step("验证设备列表并选择在线设备"):
            assert traffic_page.is_device_list_visible(), "设备列表不可见"
            traffic_page.click_online_device()
            time.sleep(3)

        with allure.step("等待套餐页面加载并验证套餐列表"):
            traffic_page.wait_loading_disappear()
            assert traffic_page.is_package_list_visible(), "流量套餐列表不可见"

        with allure.step("选择套餐"):
            traffic_page.click_package(index=0)

        with allure.step("选择支付宝 → 立即支付 → 验证跳转"):
            result = traffic_page.click_confirm_pay(method="alipay")
            assert result, "支付宝支付跳转失败"

        with allure.step("返回首页"):
            assert traffic_page.go_home(), "返回首页失败"

    @allure.title("流量充值 - 微信支付全流程验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    def test_traffic_recharge_wechat(self, driver):
        """
        完整流程：重启 APP → 从我的页面进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
        → 选择在线设备 → 验证套餐列表 → 选择微信 → 立即支付 → 跳转微信 → 返回首页
        """
        home_page = HomePage(driver)
        me_page = MePage(driver)
        traffic_page = TrafficRechargePage(driver)

        with allure.step("重置 APP 确保干净状态"):
            # 强制停止 APP 再重新启动，避免上一个测试的状态残留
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

        with allure.step("从首页进入我的页面"):
            home_page.wait_for_home_page()
            home_page.switch_to_me_tab()
            me_page.wait_for_me_page()

        with allure.step("点击流量充值入口"):
            me_page.click_service_traffic()
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert traffic_page.is_page_loaded(), "流量充值页面未加载成功"
            title = traffic_page.get_title()
            assert "流量充值" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            traffic_page.switch_to_webview(page_name="流量充值")
            traffic_page.wait_loading_disappear()

        with allure.step("验证设备列表并选择在线设备"):
            assert traffic_page.is_device_list_visible(), "设备列表不可见"
            traffic_page.click_online_device()
            time.sleep(3)

        with allure.step("等待套餐页面加载并验证套餐列表"):
            traffic_page.wait_loading_disappear()
            assert traffic_page.is_package_list_visible(), "流量套餐列表不可见"

        with allure.step("选择套餐"):
            traffic_page.click_package(index=0)

        with allure.step("选择微信 → 立即支付 → 验证跳转"):
            result = traffic_page.click_confirm_pay(method="wechat")
            assert result, "微信支付跳转失败"

        with allure.step("返回首页"):
            assert traffic_page.go_home(), "返回首页失败"
