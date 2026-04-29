"""
厨房安全页面对象
入口：智能服务总览页面 → 厨房安全卡片（.card.card3）
继承 SmartSubServicePage，仅设置 page_name

原生元素：
  - 页面标题：com.huiyun.care.viewerpro:id/title_content（文本"厨房安全"）
  - 返回按钮：com.huiyun.care.viewerpro:id/back_btn
"""
from pages.smart_sub_service_page import SmartSubServicePage


class KitchenSafetyPage(SmartSubServicePage):
    """厨房安全页面"""

    def __init__(self, driver):
        super().__init__(driver, page_name="厨房安全")
