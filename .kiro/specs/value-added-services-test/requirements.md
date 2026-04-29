# 需求文档：牵心Pro App 增值服务模块自动化测试

## 简介

本需求文档定义「牵心Pro App」增值服务模块的自动化测试范围与验收标准。增值服务模块包含设备云存储、流量充值、短信报警、智能服务（老人看护、宠物监测、厨房安全、室内外监测）、离线监测、去广告、时光相册、终身云存储共8大子模块。测试基于 Appium + Python + pytest + Allure 框架，遵循 POM 模式，覆盖所有增值服务的入口可达性、页面加载、套餐交互、订单确认及返回导航。首页设备卡片区分在线和离线两种状态，仅在线设备的云存按钮和流量充值按钮可点击进入对应服务页面，离线设备的相关按钮不可操作。

## 术语表

- **测试框架（Test_Framework）**：基于 Appium + pytest + Allure 的移动端自动化测试框架
- **页面对象（Page_Object）**：遵循 POM 模式封装的页面类，继承 BasePage 基类
- **测试用例（Test_Case）**：使用 pytest 编写、allure 装饰器标注的自动化测试方法
- **首页（Home_Page）**：APP 启动后的主页面，包含金刚区服务入口和设备列表
- **我的页面（Me_Page）**：底部导航栏「我」标签对应的个人中心页面
- **金刚区（Service_Zone）**：首页顶部横向滚动的服务图标入口区域
- **设备卡片（Device_Card）**：首页设备列表中每个设备的卡片视图，包含云存、流量等操作按钮
- **设备在线状态（Device_Online）**：设备当前已连接网络并正常工作的状态，设备卡片上的云存按钮（cloudIv）和流量充值按钮在此状态下可点击
- **设备离线状态（Device_Offline）**：设备当前未连接网络或不可用的状态，设备卡片上的云存按钮（cloudIv）和流量充值按钮在此状态下不可点击或点击无响应
- **套餐弹窗（Package_Dialog）**：选择增值服务套餐时弹出的底部弹窗
- **订单确认弹窗（Order_Confirm_Dialog）**：确认购买套餐时弹出的订单确认弹窗
- **增值服务页面（VAS_Page）**：各增值服务的详情/套餐展示页面，带支付功能的页面内嵌 WebView
- **WebView 上下文（WebView_Context）**：增值服务套餐页面使用 WebView 渲染，需切换到 WEBVIEW 上下文才能定位页面内元素
- **原生上下文（Native_Context）**：APP 原生界面的上下文（NATIVE_APP），返回按钮等原生控件在此上下文中操作
- **支付页面（Payment_Page）**：点击支付按钮后跳转的第三方支付页面（支付宝/微信），该页面禁止截图
- **支付跳转验证（Payment_Redirect_Check）**：验证支付按钮功能的方式——成功跳转到第三方支付页面后返回即代表测试通过（因第三方支付页面不允许截图和操作）
- **驱动实例（Driver）**：Appium WebDriver 会话级实例，整个测试会话共享

## 需求

### 需求 1：增值服务页面对象封装

**用户故事：** 作为自动化测试工程师，我希望为每个增值服务子模块创建独立的页面对象类，以便复用元素定位和操作方法。

#### 验收标准

1. THE Page_Object SHALL 继承 BasePage 基类，并使用 AppiumBy.ID 作为优先定位策略
2. WHEN 创建增值服务页面对象时，THE Page_Object SHALL 为以下子模块各创建独立的页面类：设备云存储、流量充值、短信报警、智能服务、老人看护、宠物监测、厨房安全、室内外监测、离线监测、去广告、时光相册、终身云存储
3. THE Page_Object SHALL 封装页面加载检测方法（is_page_loaded）、返回操作方法（click_back）和关键元素获取方法（get_title）
4. WHEN 页面包含套餐弹窗时，THE Page_Object SHALL 封装弹窗触发方法（click_package）和弹窗存在检测方法（is_dialog_displayed）
5. WHEN 页面包含订单确认弹窗时，THE Page_Object SHALL 封装订单确认弹窗的检测方法（is_order_confirm_displayed）和关闭方法（close_order_confirm）
6. THE Page_Object SHALL 使用中文注释说明每个定位器和方法的用途

### 需求 1.1：WebView 上下文切换与支付页面处理

**用户故事：** 作为自动化测试工程师，我希望页面对象能正确处理 WebView 上下文切换和第三方支付页面跳转，以便在包含 WebView 的增值服务页面中准确定位元素并验证支付功能。

#### 验收标准

1. THE Page_Object SHALL 封装上下文切换方法：switch_to_webview() 切换到 WEBVIEW 上下文，switch_to_native() 切换回 NATIVE_APP 上下文
2. WHEN 增值服务页面包含 WebView 时（设备云存储、流量充值、短信报警、离线监测、去广告、时光相册、终身云存储等带支付的页面），THE Page_Object SHALL 在操作 WebView 内元素前先调用 switch_to_webview()，操作原生控件（如返回按钮）前先调用 switch_to_native()
3. THE Page_Object SHALL 封装获取当前可用上下文列表的方法（get_contexts），用于调试和验证 WebView 是否已加载
4. WHEN 用户点击支付按钮时，THE Page_Object SHALL 封装支付跳转验证方法（verify_payment_redirect），该方法的验证逻辑为：点击支付按钮 → 检测页面已跳转到第三方支付页面（通过检测当前 Activity 或包名变化判断） → 按返回键返回到增值服务页面 → 返回成功即代表支付跳转功能正常
5. THE Page_Object SHALL 不在第三方支付页面（支付宝/微信）进行截图操作，因为第三方支付页面禁止截图
6. WHEN 从第三方支付页面返回后，THE Page_Object SHALL 自动切换回正确的上下文（NATIVE_APP 或 WEBVIEW），确保后续操作不受影响

### 需求 2：首页入口可达性测试

**用户故事：** 作为自动化测试工程师，我希望验证从首页可以正确进入各增值服务页面，以确保首页入口功能正常。

#### 验收标准

1. WHEN 用户点击首页金刚区的服务图标时，THE Test_Case SHALL 验证对应的增值服务页面成功加载
2. WHILE 设备处于 Device_Online 状态，WHEN 用户点击首页设备卡片的云存按钮（cloudIv）时，THE Test_Case SHALL 验证设备云存储页面成功加载
3. WHILE 设备处于 Device_Online 状态，WHEN 用户点击首页设备卡片的流量充值按钮时，THE Test_Case SHALL 验证流量充值页面成功加载
4. WHILE 设备处于 Device_Offline 状态，WHEN 用户点击首页设备卡片的云存按钮（cloudIv）时，THE Test_Case SHALL 验证该按钮不可点击或点击后无页面跳转
5. WHILE 设备处于 Device_Offline 状态，WHEN 用户点击首页设备卡片的流量充值按钮时，THE Test_Case SHALL 验证该按钮不可点击或点击后无页面跳转
6. THE Test_Case SHALL 在每个入口测试完成后返回首页，确保测试之间相互独立
7. THE Test_Case SHALL 使用 allure.feature 标注为「增值服务」模块，allure.story 标注为「首页入口」
8. IF 目标页面在 10 秒内未加载完成，THEN THE Test_Case SHALL 标记测试失败并附加当前页面截图

### 需求 3：我的页面入口可达性测试

**用户故事：** 作为自动化测试工程师，我希望验证从「我的」页面可以正确进入各增值服务页面，以确保个人中心入口功能正常。

#### 验收标准

1. WHEN 用户在我的页面点击「流量充值」入口时，THE Test_Case SHALL 验证流量充值页面成功加载
2. WHEN 用户在我的页面点击「短信报警」入口时，THE Test_Case SHALL 验证短信报警页面成功加载
3. WHEN 用户在我的页面点击「云存储」入口时，THE Test_Case SHALL 验证设备云存储页面成功加载
4. THE Test_Case SHALL 在每个入口测试前先导航到我的页面，测试完成后返回我的页面或首页
5. THE Test_Case SHALL 使用 allure.feature 标注为「增值服务」模块，allure.story 标注为「我的页面入口」
6. IF 目标页面在 10 秒内未加载完成，THEN THE Test_Case SHALL 标记测试失败并附加当前页面截图

### 需求 4：设备云存储服务测试

**用户故事：** 作为自动化测试工程师，我希望验证设备云存储服务的完整交互流程，以确保套餐展示和订单确认功能正常。

#### 验收标准

1. WHEN 进入设备云存储页面时，THE Test_Case SHALL 先切换到 WEBVIEW 上下文，再验证页面标题正确且套餐列表可见
2. WHILE 设备处于 Device_Online 状态，WHEN 用户从首页设备卡片云存按钮（cloudIv）进入设备云存储页面时，THE Test_Case SHALL 验证设备云存储页面成功加载
3. WHEN 用户选择一个云存储套餐时，THE Test_Case SHALL 验证订单确认弹窗正确弹出
4. WHEN 订单确认弹窗显示时，THE Test_Case SHALL 验证弹窗包含套餐信息和确认/支付按钮
5. WHEN 用户点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面（支付宝/微信），然后按返回键返回云存储页面，跳转并返回成功即代表支付功能正常
6. WHEN 用户关闭订单确认弹窗时，THE Test_Case SHALL 验证弹窗消失且返回套餐列表页面
7. THE Test_Case SHALL 标记入口测试为 P0 优先级，套餐交互测试为 P1 优先级，支付跳转测试为 P1 优先级

### 需求 5：流量充值服务测试

**用户故事：** 作为自动化测试工程师，我希望验证流量充值服务的页面加载和套餐展示功能，以确保流量充值功能正常。

#### 验收标准

1. WHEN 进入流量充值页面时，THE Test_Case SHALL 先切换到 WEBVIEW 上下文，再验证页面标题正确且流量套餐列表可见
2. WHILE 设备处于 Device_Online 状态，WHEN 用户从首页设备卡片流量充值按钮进入时，THE Test_Case SHALL 验证流量充值页面成功加载
3. WHEN 从我的页面流量充值入口进入时，THE Test_Case SHALL 验证流量充值页面成功加载
4. WHEN 用户选择流量套餐并点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回流量充值页面，跳转并返回成功即代表支付功能正常
5. THE Test_Case SHALL 验证流量充值页面返回操作可正确返回上一页面

### 需求 6：短信报警服务测试

**用户故事：** 作为自动化测试工程师，我希望验证短信报警服务的页面加载和套餐弹窗功能，以确保短信报警服务功能正常。

#### 验收标准

1. WHEN 进入短信报警页面时，THE Test_Case SHALL 先切换到 WEBVIEW 上下文，再验证页面标题正确且服务内容可见
2. WHEN 用户触发短信报警套餐弹窗时，THE Test_Case SHALL 验证套餐弹窗正确弹出且包含套餐选项
3. WHEN 用户选择套餐并点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回短信报警页面，跳转并返回成功即代表支付功能正常
4. WHEN 用户关闭短信报警套餐弹窗时，THE Test_Case SHALL 验证弹窗消失且返回短信报警页面
5. THE Test_Case SHALL 验证短信报警页面返回操作可正确返回我的页面

### 需求 7：智能服务总览及子服务测试

**用户故事：** 作为自动化测试工程师，我希望验证智能服务总览页面及其4个子服务（老人看护、宠物监测、厨房安全、室内外监测）的完整交互流程，以确保智能服务功能正常。

#### 验收标准

1. WHEN 用户从首页金刚区进入智能服务时，THE Test_Case SHALL 验证智能服务总览页面成功加载
2. WHEN 进入智能服务总览页面时，THE Test_Case SHALL 验证页面包含老人看护、宠物监测、厨房安全、室内外监测四个子服务入口
3. WHEN 用户点击老人看护入口时，THE Test_Case SHALL 验证老人看护服务页面成功加载
4. WHEN 用户在老人看护页面触发套餐弹窗时，THE Test_Case SHALL 验证套餐弹窗正确弹出且包含套餐选项
5. WHEN 用户在老人看护套餐弹窗中点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回，跳转并返回成功即代表支付功能正常
6. WHEN 用户点击宠物监测入口时，THE Test_Case SHALL 验证宠物监测服务页面成功加载
7. WHEN 用户在宠物监测页面触发套餐弹窗时，THE Test_Case SHALL 验证套餐弹窗正确弹出且包含套餐选项
8. WHEN 用户在宠物监测套餐弹窗中点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回，跳转并返回成功即代表支付功能正常
9. WHEN 用户点击厨房安全入口时，THE Test_Case SHALL 验证厨房安全服务页面成功加载
10. WHEN 用户在厨房安全页面触发套餐弹窗时，THE Test_Case SHALL 验证套餐弹窗正确弹出且包含套餐选项
11. WHEN 用户在厨房安全套餐弹窗中点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回，跳转并返回成功即代表支付功能正常
12. WHEN 用户点击室内外监测入口时，THE Test_Case SHALL 验证室内外监测服务页面成功加载
13. WHEN 用户在室内外监测页面触发套餐弹窗时，THE Test_Case SHALL 验证套餐弹窗正确弹出且包含套餐选项
14. WHEN 用户在室内外监测套餐弹窗中点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回，跳转并返回成功即代表支付功能正常
15. THE Test_Case SHALL 在每个子服务测试完成后返回智能服务总览页面
16. THE Test_Case SHALL 标记总览页面入口测试为 P0 优先级，子服务页面测试为 P0 优先级，套餐弹窗测试为 P1 优先级，支付跳转测试为 P1 优先级

### 需求 8：离线监测服务测试

**用户故事：** 作为自动化测试工程师，我希望验证离线监测服务的套餐页面和订单确认流程，以确保离线监测服务功能正常。

#### 验收标准

1. WHEN 进入离线监测套餐页面时，THE Test_Case SHALL 先切换到 WEBVIEW 上下文，再验证页面标题正确且套餐列表可见
2. WHEN 用户选择一个离线监测套餐时，THE Test_Case SHALL 验证订单确认弹窗正确弹出
3. WHEN 订单确认弹窗显示时，THE Test_Case SHALL 验证弹窗包含套餐信息和确认/支付按钮
4. WHEN 用户点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回离线监测页面，跳转并返回成功即代表支付功能正常
5. WHEN 用户关闭订单确认弹窗时，THE Test_Case SHALL 验证弹窗消失且返回套餐页面
6. THE Test_Case SHALL 验证离线监测页面返回操作可正确返回上一页面

### 需求 9：去广告服务测试

**用户故事：** 作为自动化测试工程师，我希望验证去广告服务的弹窗展示和订单确认流程，以确保去广告服务功能正常。

#### 验收标准

1. WHEN 去广告弹窗触发时，THE Test_Case SHALL 验证去广告弹窗正确显示且包含服务说明
2. WHEN 用户在去广告弹窗中选择套餐时，THE Test_Case SHALL 验证订单确认弹窗正确弹出
3. WHEN 订单确认弹窗显示时，THE Test_Case SHALL 验证弹窗包含套餐信息和确认/支付按钮
4. WHEN 用户点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回，跳转并返回成功即代表支付功能正常
5. WHEN 用户关闭去广告弹窗时，THE Test_Case SHALL 验证弹窗消失且返回原页面

### 需求 10：时光相册服务测试

**用户故事：** 作为自动化测试工程师，我希望验证时光相册服务的页面加载和订单确认流程，以确保时光相册服务功能正常。

#### 验收标准

1. WHEN 进入时光相册页面时，THE Test_Case SHALL 先切换到 WEBVIEW 上下文，再验证页面标题正确且服务内容可见
2. WHEN 用户触发时光相册订单确认弹窗时，THE Test_Case SHALL 验证确认订单弹窗正确弹出
3. WHEN 确认订单弹窗显示时，THE Test_Case SHALL 验证弹窗包含套餐信息和确认/支付按钮
4. WHEN 用户点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回时光相册页面，跳转并返回成功即代表支付功能正常
5. WHEN 用户关闭确认订单弹窗时，THE Test_Case SHALL 验证弹窗消失且返回时光相册页面
6. THE Test_Case SHALL 验证时光相册页面返回操作可正确返回上一页面

### 需求 11：终身云存储服务测试

**用户故事：** 作为自动化测试工程师，我希望验证终身云存储服务的页面加载功能，以确保终身云存储服务功能正常。

#### 验收标准

1. WHEN 进入终身云存储页面时，THE Test_Case SHALL 先切换到 WEBVIEW 上下文，再验证页面标题正确且服务内容可见
2. THE Test_Case SHALL 验证终身云存储页面包含套餐或服务说明信息
3. WHEN 用户点击支付按钮时，THE Test_Case SHALL 验证页面成功跳转到第三方支付页面，然后按返回键返回终身云存储页面，跳转并返回成功即代表支付功能正常
4. THE Test_Case SHALL 验证终身云存储页面返回操作可正确返回上一页面

### 需求 12：返回导航一致性测试

**用户故事：** 作为自动化测试工程师，我希望验证所有增值服务页面的返回导航功能一致且正确，以确保用户可以顺畅地在页面间切换。

#### 验收标准

1. WHEN 用户在任意增值服务页面点击返回按钮时，THE Test_Case SHALL 验证页面正确返回到上一级页面
2. WHEN 用户在套餐弹窗显示时点击弹窗外部区域或关闭按钮时，THE Test_Case SHALL 验证弹窗关闭且保持在当前页面
3. WHEN 用户在订单确认弹窗显示时关闭弹窗时，THE Test_Case SHALL 验证弹窗关闭且保持在当前页面
4. THE Test_Case SHALL 覆盖所有增值服务页面的返回导航验证
5. THE Test_Case SHALL 标记返回导航测试为 P1 优先级

### 需求 13：测试报告与标记规范

**用户故事：** 作为自动化测试工程师，我希望所有增值服务测试用例遵循统一的 allure 报告标记和 pytest 标记规范，以便生成清晰的测试报告。

#### 验收标准

1. THE Test_Case SHALL 使用 @allure.feature("增值服务") 标注所有增值服务测试用例
2. THE Test_Case SHALL 使用 @allure.story 按子模块分组标注（如「设备云存储」「流量充值」「短信报警」「智能服务-老人看护」等）
3. THE Test_Case SHALL 使用 @allure.title 为每个测试用例提供中文标题
4. THE Test_Case SHALL 使用 @allure.severity 标注严重程度（入口测试为 critical，交互测试为 normal）
5. THE Test_Case SHALL 使用 @pytest.mark.p0 标注入口可达性和页面加载测试，@pytest.mark.p1 标注套餐交互和弹窗测试，@pytest.mark.p2 标注边界场景测试
6. THE Test_Case SHALL 在关键验证步骤附加页面截图到 allure 报告
7. THE Test_Case SHALL 使用 with allure.step() 包裹每个测试步骤，提供中文步骤描述

### 需求 14：设备离线状态按钮不可用测试

**用户故事：** 作为自动化测试工程师，我希望验证当设备处于离线状态时，设备卡片上的云存按钮和流量充值按钮不可操作，以确保离线设备不会误导用户进入无法使用的服务页面。

#### 验收标准

1. WHILE 设备处于 Device_Offline 状态，WHEN 用户点击设备卡片的云存按钮（cloudIv）时，THE Test_Case SHALL 验证该按钮不可点击或点击后页面保持在首页不发生跳转
2. WHILE 设备处于 Device_Offline 状态，WHEN 用户点击设备卡片的流量充值按钮时，THE Test_Case SHALL 验证该按钮不可点击或点击后页面保持在首页不发生跳转
3. THE Test_Case SHALL 验证离线设备卡片上的云存按钮和流量充值按钮的视觉状态与在线设备有区分（如置灰、隐藏或禁用状态）
4. THE Test_Case SHALL 使用 allure.feature 标注为「增值服务」模块，allure.story 标注为「设备离线状态」
5. THE Test_Case SHALL 标记离线状态测试为 P0 优先级，因为离线设备的按钮可用性直接影响用户体验
