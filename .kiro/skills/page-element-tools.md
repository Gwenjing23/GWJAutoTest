---
inclusion: manual
---

# 页面元素获取工具集

本项目提供一套脚本工具，用于在编写页面对象和测试用例之前，从真实设备获取页面元素的定位器。

## 核心原则

**禁止凭空猜测元素定位器。** 所有页面对象的定位器必须通过以下工具从真实设备获取。

## 工具清单

### 1. 导出原生 UI 结构

```bash
python scripts/dump_native_ui.py [输出路径]
```

- 默认输出到 `.cache/dump_native.xml`
- 使用 `adb uiautomator dump` 导出当前页面的原生 UI 层级
- 获取 `resource-id`、`text`、`content-desc`、`bounds` 等属性

### 2. 导出 WebView DOM 结构

```bash
python scripts/dump_webview_dom.py [输出路径]
```

- 默认输出到 `.cache/dump_webview.html`
- 通过 Appium 切换到 WEBVIEW 上下文后获取 `page_source`
- 前置条件：Appium Server 已启动，APP 已在包含 WebView 的页面
- 需要 `chromedriver_114/chromedriver.exe`（从 `scripts/chromedriver_114.zip` 解压）

### 3. 解析原生 UI dump

```bash
python scripts/parse_dump.py <xml文件> [关键词1] [关键词2] ...
```

- 解析 uiautomator dump 的 XML 文件
- 不传关键词则输出所有元素
- 传关键词则只输出 text/resource-id/content-desc 中包含关键词的元素

### 4. 解析 WebView DOM（提取关键元素）

```bash
python scripts/parse_webview.py <html文件>
```

- 提取 HTML 中包含交互相关 class 的元素（button、dialog、tab、package 等）
- 去重后输出 tag、class、id

### 5. 搜索 WebView DOM 中的文本

```bash
python scripts/search_dom.py <html文件> <关键词>
```

- 搜索 HTML 中包含指定文本的元素
- 输出匹配元素及其父元素、祖父元素的 tag、class、id

### 6. 搜索 WebView DOM 中的 class（含子元素树）

```bash
python scripts/search_dom_class.py <html文件> <class关键词>
```

- 搜索 class 包含指定关键词的元素
- 输出该元素及其所有子元素的完整树结构
- 包含 class、id、type、role、aria-checked 等属性

## 标准工作流程

编写新页面对象时，按以下步骤操作：

### 步骤 1：导航到目标页面
通过 ADB 或手动操作，将 APP 导航到目标增值服务页面。

### 步骤 2：获取原生元素
```bash
python scripts/dump_native_ui.py .cache/dump_页面名.xml
python scripts/parse_dump.py .cache/dump_页面名.xml back_btn title_content
```
获取返回按钮、标题、WebView 容器等原生元素的 resource-id。

### 步骤 3：获取 WebView 元素（如果页面包含 WebView）
```bash
python scripts/dump_webview_dom.py .cache/dump_页面名_webview.html
python scripts/parse_webview.py .cache/dump_页面名_webview.html
python scripts/search_dom.py .cache/dump_页面名_webview.html 协议
python scripts/search_dom_class.py .cache/dump_页面名_webview.html popup-content
```

### 步骤 4：编写页面对象
根据获取到的真实定位器编写页面对象代码。

### 步骤 5：清理缓存
```bash
# 开发完成后清理 .cache 目录
Remove-Item -Path ".cache/*" -Force
```

## 环境准备

### chromedriver 安装
WebView 自动化需要匹配设备 Chrome 版本的 chromedriver：
```bash
# 解压 chromedriver（仅首次需要）
Expand-Archive -Path "scripts/chromedriver_114.zip" -DestinationPath "chromedriver_114" -Force
```

### conftest.py 配置
`tests/conftest.py` 中已配置 `chromedriverExecutable` 指向 `chromedriver_114/chromedriver.exe`。

## 已知的页面元素信息

### 云存储页面（已验证）
- 原生返回按钮：`com.huiyun.care.viewerpro:id/back_btn`
- 原生标题：`com.huiyun.care.viewerpro:id/title_content`（文本"云存储服务"）
- WebView 容器：`com.huiyun.care.viewerpro:id/cloud_buy_webview`
- 套餐列表：`.packages.swiper-wrapper`
- 套餐项：`.package.swiper-slide`
- 弹窗：`.pupup`（注意拼写）
- 弹窗内购买按钮：`.popup-content button.van-button--primary`（文本"立即购买"）
- 协议复选框：`.agreement-box .van-checkbox`（aria-checked 判断选中状态）
- 弹窗关闭图标：`.popup-content .close-icon`
- 支付方式：`.pay-item`（active 表示选中）

### 首页金刚区（已验证）
- 当前可见服务：智能报警、终身云存储、离线监测、去广告
- 服务名称定位：`com.huiyun.care.viewerpro:id/service_name`
- 设备卡片云存按钮：`com.huiyun.care.viewerpro:id/cloudIv`
