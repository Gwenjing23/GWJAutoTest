"""
室内外监测页面对象
入口：智能服务总览页面 → 室内外监测卡片（.card.card4）
继承 SmartSubServicePage，仅设置 page_name

原生元素：
  - 页面标题：com.huiyun.care.viewerpro:id/title_content（文本"室内外监测"）
  - 返回按钮：com.huiyun.care.viewerpro:id/back_btn
"""
from pages.smart_sub_service_page import SmartSubServicePage


class IndoorMonitorPage(SmartSubServicePage):
    """室内外监测页面"""

    def __init__(self, driver):
        super().__init__(driver, page_name="室内外监测")
