---
inclusion: auto
---

# 增值服务模块开发工作流

## 核心规则：先获取元素，再写代码

编写任何增值服务页面对象或测试用例之前，**必须**先通过 Appium 连接真实设备获取页面元素定位器。禁止凭空猜测定位器。

## 每个 task 的执行流程

### 页面对象 task

1. 通过 ADB 导航到目标页面
2. `python scripts/dump_native_ui.py .cache/dump_页面名.xml` 导出原生 UI
3. `python scripts/parse_dump.py .cache/dump_页面名.xml 关键词` 解析元素
4. 如果页面包含 WebView：
   - `python scripts/dump_webview_dom.py .cache/dump_页面名_webview.html`
   - `python scripts/parse_webview.py / search_dom.py / search_dom_class.py` 解析
5. 根据真实定位器编写页面对象代码
6. 清理 `.cache/`

### 测试用例 task

1. 确保页面对象定位器来自真实设备
2. 获取订单确认弹窗中实际包含的支付方式（支付宝/微信）
3. 根据实际支付方式决定测试用例数量：
   - 同时包含支付宝和微信 → 2 条用例
   - 仅包含一种 → 1 条用例
   - 不包含的支付方式不实现测试用例
4. `pytest --collect-only` 验证可收集
5. `pytest` 执行验证通过

## 测试用例编写经验（来自 task3 云存储模块）

### 用例精简原则
- 每个服务模块写 1-2 条全流程用例，不拆分为多条小用例
- 支付宝和微信各一条全流程用例，每条都包含：页面加载验证 → 弹窗验证 → 协议勾选 → 支付跳转
- 前置验证（页面标题、套餐列表、弹窗弹出）作为全流程的步骤，不单独成为用例

### 测试隔离问题
- 两个测试共享 session（scope=session），前一个测试的操作会影响后一个测试的页面状态
- WebView 页面有缓存，第二次进入时协议可能已选中、弹窗状态可能不同
- **解决方案**：在第二个测试开始前通过 ADB 强制停止 APP 再重新启动，确保干净状态
- 示例代码：
  ```python
  subprocess.run("adb -s {udid} shell am force-stop {package}", shell=True, ...)
  time.sleep(2)
  subprocess.run("adb -s {udid} shell am start -n {package}/{activity}", shell=True, ...)
  time.sleep(8)
  ```

## WebView 页面注意事项

- 截图必须在 NATIVE_APP 上下文中执行，WEBVIEW 中截图会导致 socket hang up
- `switch_to_webview()` 前先切回 NATIVE，让 Appium 重新建立 Chromedriver 连接
- WebView 内 div 元素点击用 JavaScript：`driver.execute_script("arguments[0].click();", element)`
- 进入 WebView 页面后先调用 `wait_loading_disappear()` 等待 loading 消失（先等 5 秒再轮询）
- conftest.py 已配置 `chromedriverExecutable` 指向 `chromedriver_114/chromedriver.exe`
- 避免在 WEBVIEW 和 NATIVE 之间频繁切换，会导致 Chromedriver 会话断开

## 支付跳转验证策略

### 支付宝（内嵌 SDK）
- 包名不变（仍为 com.huiyun.care.viewerpro）
- 通过检测 Activity 变化判断跳转（如 `com.alipay.sdk.app.H5PayActivity`）
- Activity 关键词：`alipay`、`H5PayActivity`
- 跳转后等待 3 秒，按返回键返回，检测 Activity 恢复

### 微信支付（跳转微信 APP）
- 包名变为 `com.tencent.mm`
- 通过检测包名变化判断跳转
- 跳转后等待 3 秒
- 微信支付页面按返回键会弹出「放弃本次支付？」对话框，且微信 UI 被保护无法通过 uiautomator 获取元素
- **解决方案**：通过 ADB `am force-stop com.tencent.mm` 强制杀掉微信
- 杀掉微信后可能回到桌面（非原 APP），需要通过 ADB `am start` 重新拉起原 APP

### 云存储页面特有行为
- 进入页面后套餐弹窗自动弹出（有默认选中套餐）
- 弹窗无关闭按钮，按返回键会直接退出页面
- 购买流程：勾选协议 → 点击「立即购买」→ 订单确认弹窗 → 选择支付方式 → 点击「确认开通」→ 支付跳转
- 订单确认弹窗有关闭图标（`.close-icon`），可通过 JS 点击关闭

## 已验证的通用原生元素

- 返回按钮：`com.huiyun.care.viewerpro:id/back_btn`
- 页面标题：`com.huiyun.care.viewerpro:id/title_content`
- 首页设备卡片云存按钮：`com.huiyun.care.viewerpro:id/cloudIv`
- 金刚区服务名称：`com.huiyun.care.viewerpro:id/service_name`

## 已验证的云存储 WebView 元素

- 套餐列表：`.packages.swiper-wrapper`
- 套餐项：`.package.swiper-slide`
- 套餐弹窗：`.pupup`（注意拼写）
- 「立即购买」按钮：`.popup-content button.van-button--primary`
- 协议复选框：`.agreement-box .van-checkbox`（aria-checked 判断状态）
- 订单确认弹窗：`.order-payment`
- 订单关闭图标：`.order-payment .close-icon`
- 支付方式项：`.pay-item`（第一个支付宝，第二个微信）
- 「确认开通」按钮：`.buy_btn`
- loading 弹窗：`.van-toast--loading`（display:none 表示已消失）

## 临时文件管理

- dump 文件输出到 `.cache/`（已在 `.gitignore`）
- 每个 task 完成后清理 `.cache/`
- `chromedriver_114.zip` 在 `scripts/`，解压后的 `chromedriver_114/` 在 `.gitignore`
