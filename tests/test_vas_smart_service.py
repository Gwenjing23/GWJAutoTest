"""
智能服务模块自动化测试用例
入口：首页金刚区「智能报警」→ 智能服务总览页面 → 4 个子服务
完整流程：从首页进入总览 → 验证总览页面 → 点击子服务 → 验证子服务页面
→ 点击立即开通 → 验证支付跳转 → 返回首页

子服务结构相同，使用参数化测试覆盖 4 个子服务
"""
import time
import subprocess
import pytest
import allure
from pages.home_page import HomePage
from pages.smart_service_page import SmartServicePage
from pages.elder_care_page import ElderCarePage
from pages.pet_monitor_page import PetMonitorPage
from pages.kitchen_safety_page import KitchenSafetyPage
from pages.indoor_monitor_page import IndoorMonitorPage


# ==================== 参数化数据 ====================

# 子服务参数：(子服务名称, 总览页面点击方法名, 页面对象类, 页面标题关键词)
SUB_SERVICES = [
    ("老人看护", "click_elder_care", ElderCarePage, "老人看护"),
    ("宠物监测", "click_pet_monitor", PetMonitorPage, "宠物监测"),
    ("厨房安全", "click_kitchen_safety", KitchenSafetyPage, "厨房安全"),
    ("室内外监测", "click_indoor_monitor", IndoorMonitorPage, "室内外监测"),
]


def _restart_app(driver):
    """通过 ADB 重启 APP 确保干净状态"""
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


def _navigate_to_sub_service(driver, click_method_name):
    """
    从首页导航到指定子服务页面
    首页 → 金刚区「智能报警」→ 总览页面 → 点击子服务卡片
    每次导航前先重启 APP 确保干净状态
    """
    import subprocess
    home_page = HomePage(driver)
    smart_page = SmartServicePage(driver)

    # 重启 APP 确保干净状态（避免 Chromedriver 会话残留）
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

    # 强制切换到 NATIVE 上下文（修复 Chromedriver 断开后的代理问题）
    try:
        driver.switch_to.context("NATIVE_APP")
    except Exception:
        pass
    # 验证 Appium 连接正常
    try:
        _ = driver.current_activity
    except Exception:
        time.sleep(3)

    with allure.step("从首页进入智能服务总览页面"):
        home_page.wait_for_home_page()
        home_page.click_service_by_name("智能报警")
        time.sleep(3)

    with allure.step("验证总览页面加载"):
        assert smart_page.is_page_loaded(), "智能服务总览页面未加载成功"

    with allure.step("切换 WEBVIEW，等待 loading 消失"):
        smart_page.switch_to_webview(page_name="AI智能服务")
        smart_page.wait_loading_disappear()

    with allure.step("点击子服务卡片"):
        # 通过方法名动态调用对应的点击方法
        click_method = getattr(smart_page, click_method_name)
        click_method()


@allure.feature("增值服务")
@allure.story("智能服务")
class TestSmartService:
    """智能服务测试类"""

    @allure.title("智能服务 - 总览页面加载验证")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    def test_smart_service_overview(self, driver):
        """
        验证智能服务总览页面加载成功，4 个子服务入口可见
        # Feature: value-added-services-test, Property 7: 智能服务子项入口可达性
        """
        home_page = HomePage(driver)
        smart_page = SmartServicePage(driver)

        with allure.step("从首页进入智能服务总览页面"):
            home_page.wait_for_home_page()
            home_page.click_service_by_name("智能报警")
            time.sleep(3)

        with allure.step("验证页面标题"):
            assert smart_page.is_page_loaded(), "智能服务总览页面未加载成功"
            title = smart_page.get_title()
            assert "智能" in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            smart_page.switch_to_webview(page_name="AI智能服务")
            smart_page.wait_loading_disappear()

        with allure.step("验证服务列表可见"):
            assert smart_page.is_service_list_visible(), "智能服务列表不可见"

        with allure.step("返回首页"):
            assert smart_page.go_home(), "返回首页失败"

    @allure.title("智能服务 - {service_name} - 支付宝支付全流程")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    @pytest.mark.parametrize(
        "service_name, click_method, page_class, title_keyword",
        SUB_SERVICES,
        ids=["老人看护", "宠物监测", "厨房安全", "室内外监测"],
    )
    def test_smart_service_alipay(
        self, driver, service_name, click_method, page_class, title_keyword
    ):
        """
        子服务支付宝全流程：从首页进入总览 → 点击子服务 → 验证页面
        → 点击立即开通 → 验证支付宝跳转 → 返回首页
        # Feature: value-added-services-test, Property 5: 支付跳转与返回验证
        # Feature: value-added-services-test, Property 7: 智能服务子项入口可达性
        """
        sub_page = page_class(driver)

        with allure.step(f"导航到{service_name}页面"):
            _navigate_to_sub_service(driver, click_method)

        with allure.step(f"验证{service_name}页面标题"):
            # 从总览页面点击卡片后需切回 NATIVE 验证原生标题
            sub_page.switch_to_native()
            time.sleep(2)
            assert sub_page.is_page_loaded(), f"{service_name}页面未加载成功"
            title = sub_page.get_title()
            assert title_keyword in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            sub_page.switch_to_webview(page_name=service_name)
            sub_page.wait_loading_disappear()

        with allure.step("验证弹窗显示"):
            assert sub_page.is_popup_displayed(), f"{service_name}弹窗未显示"

        with allure.step("支付宝支付全流程"):
            result = sub_page.click_confirm_pay(method="alipay")
            assert result, f"{service_name}支付宝支付跳转失败"

        with allure.step("返回首页"):
            assert sub_page.go_home(), "返回首页失败"

    @allure.title("智能服务 - {service_name} - 微信支付全流程")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.p0
    @pytest.mark.vas
    @pytest.mark.webview
    @pytest.mark.payment
    @pytest.mark.parametrize(
        "service_name, click_method, page_class, title_keyword",
        SUB_SERVICES,
        ids=["老人看护", "宠物监测", "厨房安全", "室内外监测"],
    )
    def test_smart_service_wechat(
        self, driver, service_name, click_method, page_class, title_keyword
    ):
        """
        子服务微信全流程：重启 APP → 从首页进入总览 → 点击子服务 → 验证页面
        → 点击立即开通 → 验证微信跳转 → 返回首页
        # Feature: value-added-services-test, Property 5: 支付跳转与返回验证
        # Feature: value-added-services-test, Property 7: 智能服务子项入口可达性
        """
        sub_page = page_class(driver)

        with allure.step(f"导航到{service_name}页面"):
            _navigate_to_sub_service(driver, click_method)

        with allure.step(f"验证{service_name}页面标题"):
            sub_page.switch_to_native()
            time.sleep(2)
            assert sub_page.is_page_loaded(), f"{service_name}页面未加载成功"
            title = sub_page.get_title()
            assert title_keyword in title, f"页面标题不正确，实际为: {title}"

        with allure.step("切换 WEBVIEW，等待 loading 消失"):
            sub_page.switch_to_webview(page_name=service_name)
            sub_page.wait_loading_disappear()

        with allure.step("验证弹窗显示"):
            assert sub_page.is_popup_displayed(), f"{service_name}弹窗未显示"

        with allure.step("微信支付全流程"):
            result = sub_page.click_confirm_pay(method="wechat")
            assert result, f"{service_name}微信支付跳转失败"

        with allure.step("返回首页"):
            assert sub_page.go_home(), "返回首页失败"
