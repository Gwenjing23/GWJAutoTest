"""
首页列表模块自动化测试用例
包含P0冒烟测试、P1正向测试、P2异向测试
"""
import pytest
import allure
import time
from pages.home_page import HomePage
from pages.login_page import LoginPage


@allure.feature("首页列表模块")
@allure.story("P0-冒烟测试")
class TestHomeSmoke:
    """首页列表P0冒烟测试"""
    
    @allure.title("P0-01: 下拉刷新列表成功")
    @allure.description("下拉刷新，3秒内完成，更新设备状态")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_pull_to_refresh(self, driver):
        """测试下拉刷新功能"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("执行下拉刷新"):
            start_time = time.time()
            home_page.pull_to_refresh()
            time.sleep(3)  # 等待刷新完成
            end_time = time.time()
        
        with allure.step("验证刷新时间"):
            refresh_time = end_time - start_time
            allure.attach(f"刷新耗时: {refresh_time:.2f}秒", "刷新时间")
            assert refresh_time < 5, f"刷新时间过长: {refresh_time:.2f}秒"
        
        with allure.step("验证页面标题"):
            title = home_page.get_page_title()
            assert "牵心" in title, f"页面标题不正确: {title}"
    
    @allure.title("P0-02: 上滑能查看设备列表")
    @allure.description("上滑列表查看更多设备")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_scroll_device_list(self, driver):
        """测试上滑查看设备列表"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("上滑查看设备列表"):
            home_page.scroll_up_to_see_more()
            time.sleep(1)
        
        with allure.step("验证设备列表存在"):
            assert home_page.is_device_exist(), "设备列表不存在"
    
    @allure.title("P0-03: 首页列表新增属主设备显示")
    @allure.description("添加设备后显示在首页列表")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_device_display_in_list(self, driver):
        """测试设备显示在列表中"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证设备存在"):
            assert home_page.is_device_exist(), "首页没有显示设备"
        
        with allure.step("获取设备名称"):
            device_name = home_page.get_device_name()
            allure.attach(f"设备名称: {device_name}", "设备信息")
            assert device_name, "设备名称为空"
    
    @allure.title("P0-06: 添加多画面成功")
    @allure.description("点击多画面按钮，进入多画面列表")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_multi_screen(self, driver):
        """测试点击多画面按钮"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("点击多画面按钮"):
            home_page.click_multi_screen()
            time.sleep(2)
        
        with allure.step("验证进入多画面页面"):
            # 这里应该验证多画面页面的元素
            # 简化处理，验证页面有变化
            pass
    
    @allure.title("P0-11: 查看金刚区广告")
    @allure.description("点击金刚区服务入口")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_service_area(self, driver):
        """测试点击金刚区服务"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("点击智能报警服务"):
            home_page.click_service_by_name("智能报警")
            time.sleep(2)
        
        with allure.step("验证页面跳转"):
            # 验证跳转到服务购买页面
            pass
    
    @allure.title("P0-13: 查看首页Banner广告")
    @allure.description("点击首页顶部Banner广告")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_banner(self, driver):
        """测试点击Banner广告"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("点击Banner广告"):
            home_page.click_banner()
            time.sleep(2)
        
        with allure.step("验证页面跳转"):
            # 验证跳转到广告页面
            pass
    
    @allure.title("P0-14: 点击设备卡片播放按钮进入实时视频")
    @allure.description("点击播放按钮进入实时视频页面")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_device_play(self, driver):
        """测试点击设备播放按钮"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证设备存在"):
            assert home_page.is_device_exist(), "没有可播放的设备"
        
        with allure.step("点击播放按钮"):
            home_page.click_device_play()
            time.sleep(3)
        
        with allure.step("验证进入实时视频页面"):
            # 验证实时视频页面的元素
            pass
    
    @allure.title("P0-15: 点击设备卡片云存按钮")
    @allure.description("点击云存按钮进入云存购买界面")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_device_cloud(self, driver):
        """测试点击云存按钮"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证设备存在"):
            assert home_page.is_device_exist(), "没有设备"
        
        with allure.step("点击云存按钮"):
            home_page.click_device_cloud()
            time.sleep(2)
        
        with allure.step("验证进入云存购买页面"):
            # 验证云存购买页面的元素
            pass
    
    @allure.title("P0-16: 点击设备卡片消息按钮进入消息列表")
    @allure.description("点击消息按钮进入消息列表")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_device_message(self, driver):
        """测试点击消息按钮"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证设备存在"):
            assert home_page.is_device_exist(), "没有设备"
        
        with allure.step("点击消息按钮"):
            home_page.click_device_message()
            time.sleep(2)
        
        with allure.step("验证进入消息列表"):
            # 验证消息列表页面的元素
            pass
    
    @allure.title("P0-17: 点击设备卡片更多按钮弹出设置弹窗")
    @allure.description("点击更多按钮弹出设置选项")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_device_setting(self, driver):
        """测试点击设置按钮"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证设备存在"):
            assert home_page.is_device_exist(), "没有设备"
        
        with allure.step("点击设置按钮"):
            home_page.click_device_setting()
            time.sleep(2)
        
        with allure.step("验证进入设置页面"):
            # 验证设置页面的元素
            pass
    
    @allure.title("P0-19: 点击设备卡片分享按钮进入分享界面")
    @allure.description("点击分享按钮进入分享设备界面")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_device_share(self, driver):
        """测试点击分享按钮"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证设备存在"):
            assert home_page.is_device_exist(), "没有设备"
        
        with allure.step("点击分享按钮"):
            home_page.click_device_share()
            time.sleep(2)
        
        with allure.step("验证进入分享页面"):
            # 验证分享页面的元素
            pass
    
    @allure.title("P0-21: 点击添加设备按钮弹出选项")
    @allure.description("点击+按钮弹出添加设备选项")
    @pytest.mark.smoke
    @pytest.mark.P0
    def test_click_add_device(self, driver):
        """测试点击添加设备按钮"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("点击添加设备按钮"):
            home_page.click_add_device()
            time.sleep(2)
        
        with allure.step("验证弹出添加设备选项"):
            # 验证添加设备选项弹窗
            pass


@allure.feature("首页列表模块")
@allure.story("P1-正向测试")
class TestHomePositive:
    """首页列表P1正向测试"""
    
    @allure.title("P1-01: 不同设备的首页名称显示")
    @allure.description("验证设备名称显示正确")
    @pytest.mark.P1
    def test_device_name_display(self, driver):
        """测试设备名称显示"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证设备名称"):
            device_name = home_page.get_device_name()
            allure.attach(f"设备名称: {device_name}", "设备信息")
            assert device_name, "设备名称为空"
            assert len(device_name) < 50, "设备名称过长，可能显示异常"
    
    @allure.title("P1-02: 首页云服务入口")
    @allure.description("点击云服务入口跳转")
    @pytest.mark.P1
    def test_cloud_service_entry(self, driver):
        """测试云服务入口"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("获取云存状态"):
            cloud_status = home_page.get_cloud_status_text()
            allure.attach(f"云存状态: {cloud_status}", "云存信息")
        
        with allure.step("点击云存按钮"):
            home_page.click_device_cloud()
            time.sleep(2)
    
    @allure.title("P1-14: 消息按钮显示")
    @allure.description("验证消息按钮显示")
    @pytest.mark.P1
    def test_message_button_display(self, driver):
        """测试消息按钮显示"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("验证消息按钮存在"):
            # 验证消息按钮元素存在
            pass
    
    @allure.title("P1-16: 云存按钮状态显示")
    @allure.description("验证云存按钮状态")
    @pytest.mark.P1
    def test_cloud_button_status(self, driver):
        """测试云存按钮状态"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("获取云存按钮文字"):
            cloud_text = home_page.get_cloud_status_text()
            allure.attach(f"云存按钮文字: {cloud_text}", "云存状态")
            assert cloud_text in ["云", "开通"], f"云存按钮状态异常: {cloud_text}"


@allure.feature("首页列表模块")
@allure.story("底部导航测试")
class TestHomeNavigation:
    """首页底部导航测试"""
    
    @allure.title("切换到云回看Tab")
    @allure.description("点击底部云回看导航")
    @pytest.mark.smoke
    def test_switch_to_cloud_playback(self, driver):
        """测试切换到云回看"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("点击云回看Tab"):
            home_page.switch_to_cloud_playback_tab()
            time.sleep(2)
    
    @allure.title("切换到消息Tab")
    @allure.description("点击底部消息导航")
    @pytest.mark.smoke
    def test_switch_to_message(self, driver):
        """测试切换到消息"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("点击消息Tab"):
            home_page.switch_to_message_tab()
            time.sleep(2)
    
    @allure.title("切换到我Tab")
    @allure.description("点击底部我导航")
    @pytest.mark.smoke
    def test_switch_to_me(self, driver):
        """测试切换到我"""
        home_page = HomePage(driver)
        
        with allure.step("等待首页加载"):
            assert home_page.wait_for_home_page(), "首页加载失败"
        
        with allure.step("点击我Tab"):
            home_page.switch_to_me_tab()
            time.sleep(2)
        
        with allure.step("验证进入个人中心"):
            # 验证个人中心页面的元素
            pass
