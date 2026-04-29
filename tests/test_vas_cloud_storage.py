"""
设备云存储模块自动化测试用例
入口：首页设备卡片的云存按钮（cloudIv）
完整流程：进入 → loading → 页面验证 → 勾选协议 → 立即购买 → 订单确认 → 选择支付方式 → 确认开通 → 支付跳转 → 返回
"""
import time
import pytest
import allure
from pages.home_page import HomePage
from pages.cloud_storage_page import CloudStoragePage


@allure.feature("增值服务")
@allure.story("设备云存储")
class TestCloudStorage:
    """设备云存储测试类"""

    @allure.title("设备云存储 - 支付宝支付全流程验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    def test_cloud_storage_alipay(self, driver):
        """
        完整流程：页面加载 → 套餐弹窗 → 勾选协议 → 立即购买
        → 订单确认弹窗 → 选择支付宝 → 确认开通 → 跳转支付宝 → 返回
        """
        import subprocess
        home_page = HomePage(driver)
        cloud_page = CloudStoragePage(driver)

        with allure.step("重启 APP 确保干净状态"):
            udid = driver.capabilities.get('udid', '6HJDU20410023436')
            subprocess.run(f"adb -s {udid} shell am force-stop com.huiyun.care.viewerpro",
                           shell=True, capture_output=True, text=True, timeout=10)
            time.sleep(2)
            subprocess.run(f"adb -s {udid} shell am start -n com.huiyun.care.viewerpro/com.huiyun.care.viewer.ad.AdvertisingActivity",
                           shell=True, capture_output=True, text=True, timeout=10)
            time.sleep(8)

        with allure.step("从首页进入云存储页面"):
            home_page.wait_for_home_page()
            home_page.click_device_cloud()
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert cloud_page.is_page_loaded(), "设备云存储页面未加载成功"
            title = cloud_page.get_title()
            assert "云存储" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            cloud_page.switch_to_webview(page_name="设备云存储")
            cloud_page.wait_loading_disappear()

        with allure.step("验证套餐列表和弹窗"):
            assert cloud_page.is_package_list_visible(), "套餐列表不可见"
            assert cloud_page.is_package_popup_displayed(), "套餐弹窗未弹出"

        with allure.step("勾选协议并点击「立即购买」"):
            cloud_page.check_agreement()
            time.sleep(1)
            cloud_page.click_buy()
            time.sleep(3)

        with allure.step("验证订单确认弹窗"):
            assert cloud_page.is_order_confirm_displayed(), "订单确认弹窗未弹出"

        with allure.step("选择支付宝 → 确认开通 → 验证跳转"):
            result = cloud_page.click_confirm_pay(method="alipay")
            assert result, "支付宝支付跳转失败"

        with allure.step("返回首页"):
            assert cloud_page.go_home(), "返回首页失败"

    @allure.title("设备云存储 - 微信支付全流程验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    def test_cloud_storage_wechat(self, driver):
        """
        完整流程：页面加载 → 套餐弹窗 → 勾选协议 → 立即购买
        → 订单确认弹窗 → 选择微信 → 确认开通 → 跳转微信 → 返回
        """
        import subprocess
        home_page = HomePage(driver)
        cloud_page = CloudStoragePage(driver)

        with allure.step("重置 APP 确保干净状态"):
            # 强制停止 APP 再重新启动，避免上一个测试的状态残留
            subprocess.run(
                "adb -s 6HJDU20410023436 shell am force-stop com.huiyun.care.viewerpro",
                shell=True, capture_output=True, text=True, timeout=10
            )
            time.sleep(2)
            subprocess.run(
                "adb -s 6HJDU20410023436 shell am start -n com.huiyun.care.viewerpro/com.huiyun.care.viewer.ad.AdvertisingActivity",
                shell=True, capture_output=True, text=True, timeout=10
            )
            time.sleep(8)

        with allure.step("从首页进入云存储页面"):
            home_page.wait_for_home_page()
            home_page.click_device_cloud()
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert cloud_page.is_page_loaded(), "设备云存储页面未加载成功"
            title = cloud_page.get_title()
            assert "云存储" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            cloud_page.switch_to_webview(page_name="设备云存储")
            cloud_page.wait_loading_disappear()

        with allure.step("验证套餐列表和弹窗"):
            assert cloud_page.is_package_list_visible(), "套餐列表不可见"
            assert cloud_page.is_package_popup_displayed(), "套餐弹窗未弹出"

        with allure.step("勾选协议并点击「立即购买」"):
            cloud_page.check_agreement()
            time.sleep(1)
            cloud_page.click_buy()
            time.sleep(3)

        with allure.step("验证订单确认弹窗"):
            assert cloud_page.is_order_confirm_displayed(timeout=10), "订单确认弹窗未弹出"

        with allure.step("选择微信 → 确认开通 → 验证跳转"):
            result = cloud_page.click_confirm_pay(method="wechat")
            assert result, "微信支付跳转失败"

        with allure.step("返回首页"):
            assert cloud_page.go_home(), "返回首页失败"
