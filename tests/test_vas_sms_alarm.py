"""
短信报警模块自动化测试用例
入口：我的页面「短信报警」
完整流程：从我的页面进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
→ 验证套餐列表 → 点击购买 → 选择支付方式 → 验证支付跳转 → 返回首页
"""
import time
import subprocess
import pytest
import allure
from pages.home_page import HomePage
from pages.me_page import MePage
from pages.sms_alarm_page import SmsAlarmPage


@allure.feature("增值服务")
@allure.story("短信报警")
class TestSmsAlarm:
    """短信报警测试类"""

    @allure.title("短信报警 - 支付宝支付全流程验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    def test_sms_alarm_alipay(self, driver):
        """
        完整流程：从我的页面进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
        → 验证套餐列表 → 点击购买 → 选择支付宝 → 跳转支付宝 → 返回首页
        """
        import subprocess
        home_page = HomePage(driver)
        me_page = MePage(driver)
        sms_page = SmsAlarmPage(driver)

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

        with allure.step("点击短信报警入口"):
            me_page.click_service_sms()
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert sms_page.is_page_loaded(), "短信报警页面未加载成功"
            title = sms_page.get_title()
            assert "短信报警" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            sms_page.switch_to_webview(page_name="短信报警")
            sms_page.wait_loading_disappear()

        with allure.step("验证套餐列表"):
            assert sms_page.is_package_list_visible(), "短信报警套餐列表不可见"

        with allure.step("点击购买 → 选择支付宝 → 验证跳转"):
            result = sms_page.click_confirm_pay(method="alipay")
            assert result, "支付宝支付跳转失败"

        with allure.step("返回首页"):
            assert sms_page.go_home(), "返回首页失败"

    @allure.title("短信报警 - 微信支付全流程验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    def test_sms_alarm_wechat(self, driver):
        """
        完整流程：重启 APP → 从我的页面进入 → 页面标题验证 → 切换 WEBVIEW → 等待 loading
        → 验证套餐列表 → 点击购买 → 选择微信 → 跳转微信 → 返回首页
        """
        home_page = HomePage(driver)
        me_page = MePage(driver)
        sms_page = SmsAlarmPage(driver)

        with allure.step("重置 APP 确保干净状态"):
            # 从 driver.capabilities 获取 udid，避免硬编码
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

        with allure.step("点击短信报警入口"):
            me_page.click_service_sms()
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert sms_page.is_page_loaded(), "短信报警页面未加载成功"
            title = sms_page.get_title()
            assert "短信报警" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            sms_page.switch_to_webview(page_name="短信报警")
            sms_page.wait_loading_disappear()

        with allure.step("验证套餐列表"):
            assert sms_page.is_package_list_visible(), "短信报警套餐列表不可见"

        with allure.step("点击购买 → 选择微信 → 验证跳转"):
            result = sms_page.click_confirm_pay(method="wechat")
            assert result, "微信支付跳转失败"

        with allure.step("返回首页"):
            assert sms_page.go_home(), "返回首页失败"
