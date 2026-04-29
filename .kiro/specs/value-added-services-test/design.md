# 技术设计文档：牵心Pro App 增值服务模块自动化测试

## 概述

本设计文档定义「牵心Pro App」增值服务模块自动化测试的技术架构与实现方案。测试覆盖8大增值服务子模块（设备云存储、流量充值、短信报警、智能服务4子项、离线监测、去广告、时光相册、终身云存储）的入口可达性、页面加载、WebView 上下文切换、套餐交互、订单确认弹窗、支付跳转验证及返回导航。

核心技术挑战：
- 增值服务页面使用 WebView 渲染，需要 NATIVE_APP ↔ WEBVIEW 上下文切换
- 第三方支付页面（支付宝/微信）禁止截图，采用「跳转 → 返回」验证策略
- 入口分布在首页（金刚区、设备卡片）和我的页面（更多服务区），需统一导航逻辑

设计决策：
1. 采用分层 Page Object 架构：`VASBasePage` 基类封装 WebView 切换和支付验证通用逻辑，各子模块页面继承
2. 测试用例按入口维度（首页/我的页面）和服务维度（8大子模块）组织
3. 支付验证统一使用 Activity/包名变化检测，不依赖第三方支付页面元素
4. **元素定位策略**：所有页面对象的元素定位器必须通过 Appium 连接真实设备，使用 `uiautomator dump` 或 Appium Inspector 获取真实页面元素后再编写。实现任务中需先通过 ADB 命令 `adb shell uiautomator dump /sdcard/dump.xml` 导出页面 UI 结构，解析 XML 获取元素的 resource-id、text、content-desc 等属性，再填入页面对象的定位器。WebView 内的元素需切换到 WEBVIEW 上下文后通过 Chrome DevTools 或 `driver.page_source` 获取 DOM 结构。禁止凭空猜测元素定位器。

## 架构

### 整体架构

```mermaid
graph TD
    subgraph 测试层
        TC[测试用例 tests/test_vas_*.py]
    end
    
    subgraph 页面对象层
        VBP[VASBasePage<br/>WebView切换 + 支付验证]
        CSP[CloudStoragePage]
        TRP[TrafficRechargePage]
        SMP[SmsAlarmPage]
        SSP[SmartServicePage]
        ECP[ElderCarePage]
        PMP[PetMonitorPage]
        KSP[KitchenSafetyPage]
        IMP[IndoorMonitorPage]
        OMP[OfflineMonitorPage]
        RAP[RemoveAdsPage]
        TAP[TimeAlbumPage]
        LCP[LifetimeCloudPage]
    end
    
    subgraph 框架层
        BP[BasePage<br/>utils/base_page.py]
        HP[HomePage<br/>pages/home_page.py]
        MP[MePage<br/>pages/me_page.py]
    end
    
    subgraph 基础设施
        DR[Appium Driver<br/>conftest.py session级]
        CF[Settings<br/>config/settings.py]
    end
    
    TC --> VBP
    TC --> HP
    TC --> MP
    VBP --> BP
    CSP --> VBP
    TRP --> VBP
    SMP --> VBP
    SSP --> BP
    ECP --> VBP
    PMP --> VBP
    KSP --> VBP
    IMP --> VBP
    OMP --> VBP
    RAP --> VBP
    TAP --> VBP
    LCP --> VBP
    HP --> BP
    MP --> BP
    BP --> DR
    DR --> CF
```

### 测试执行流程

```mermaid
sequenceDiagram
    participant T as 测试用例
    participant HP as HomePage/MePage
    participant VP as VAS页面对象
    participant D as Appium Driver
    
    T->>HP: 导航到入口
    HP->>D: 点击服务入口
    T->>VP: 初始化页面对象
    VP->>D: switch_to_webview()
    D-->>VP: WEBVIEW上下文
    VP->>VP: 验证页面加载
    VP->>VP: 操作套餐/弹窗
    
    Note over VP,D: 支付跳转验证流程
    VP->>D: 点击支付按钮
    VP->>D: 检测Activity变化
    D-->>VP: 已跳转第三方支付
    VP->>D: press_keycode(BACK)
    VP->>D: 检测已返回VAS页面
    VP->>D: switch_to_native()
    VP->>D: 点击返回按钮
    D-->>T: 返回上一页面
```

## 组件与接口

### 1. VASBasePage（增值服务基类）

文件路径：`pages/vas_base_page.py`

继承 `BasePage`，封装所有增值服务页面的通用能力。

```python
class VASBasePage(BasePage):
    """增值服务页面基类"""
    
    # 通用定位器
    _BACK_BUTTON: tuple          # 返回按钮
    _PAGE_TITLE: tuple           # 页面标题
    
    # 上下文切换
    def get_contexts(self) -> list: ...
    def switch_to_webview(self, timeout=10) -> bool: ...
    def switch_to_native(self) -> None: ...
    
    # 页面状态
    def is_page_loaded(self, timeout=10) -> bool: ...
    def get_title(self) -> str: ...
    def click_back(self) -> None: ...
    
    # 支付跳转验证
    def verify_payment_redirect(self, pay_button_locator: tuple) -> bool: ...
    
    # 弹窗操作
    def is_dialog_displayed(self, dialog_locator: tuple, timeout=5) -> bool: ...
    def close_dialog(self, close_locator: tuple) -> None: ...
```

关键方法说明：

- `switch_to_webview()`：遍历 `driver.contexts`，切换到第一个 WEBVIEW 上下文。若超时未找到 WEBVIEW，打印当前页面名称和可用上下文列表，调用 `pytest.skip(f"{page_name} 页面获取不到 WEBVIEW 上下文，需修改 Android 代码开启 WebView 调试")` 跳过测试，而非直接失败。
- `verify_payment_redirect()`：点击支付按钮 → 等待 Activity/包名变化（检测离开当前APP） → 按返回键 → 验证回到增值服务页面。不在第三方支付页面截图。
- `switch_to_native()`：切换回 `NATIVE_APP` 上下文。

### 2. 各子模块页面对象

每个子模块继承 `VASBasePage`，定义自身特有的定位器和操作方法。

| 页面类 | 文件 | 职责 |
|--------|------|------|
| `CloudStoragePage` | `pages/cloud_storage_page.py` | 设备云存储：套餐列表、订单确认弹窗、支付 |
| `TrafficRechargePage` | `pages/traffic_recharge_page.py` | 流量充值：套餐列表、支付 |
| `SmsAlarmPage` | `pages/sms_alarm_page.py` | 短信报警：套餐弹窗、支付 |
| `SmartServicePage` | `pages/smart_service_page.py` | 智能服务总览：4个子服务入口（继承BasePage即可，原生页面） |
| `ElderCarePage` | `pages/elder_care_page.py` | 老人看护：套餐弹窗、支付 |
| `PetMonitorPage` | `pages/pet_monitor_page.py` | 宠物监测：套餐弹窗、支付 |
| `KitchenSafetyPage` | `pages/kitchen_safety_page.py` | 厨房安全：套餐弹窗、支付 |
| `IndoorMonitorPage` | `pages/indoor_monitor_page.py` | 室内外监测：套餐弹窗、支付 |
| `OfflineMonitorPage` | `pages/offline_monitor_page.py` | 离线监测：套餐列表、订单确认弹窗、支付 |
| `RemoveAdsPage` | `pages/remove_ads_page.py` | 去广告：弹窗、订单确认弹窗、支付 |
| `TimeAlbumPage` | `pages/time_album_page.py` | 时光相册：订单确认弹窗、支付 |
| `LifetimeCloudPage` | `pages/lifetime_cloud_page.py` | 终身云存储：套餐/服务说明、支付 |

各子模块页面接口模式一致：

```python
class CloudStoragePage(VASBasePage):
    """设备云存储页面"""
    
    # WebView 内元素定位（通过 Appium 连接真实设备获取）
    # 原生元素：通过 adb shell uiautomator dump 获取 resource-id
    # WebView 元素：切换到 WEBVIEW 上下文后通过 driver.page_source 获取 DOM
    _PACKAGE_LIST: tuple         # 套餐列表
    _PACKAGE_ITEM: tuple         # 套餐项
    _PAY_BUTTON: tuple           # 支付按钮
    _ORDER_CONFIRM_DIALOG: tuple # 订单确认弹窗
    _ORDER_CLOSE_BUTTON: tuple   # 弹窗关闭按钮
    
    def is_package_list_visible(self) -> bool: ...
    def click_package(self, index=0) -> None: ...
    def is_order_confirm_displayed(self) -> bool: ...
    def close_order_confirm(self) -> None: ...
    def click_pay(self) -> bool: ...  # 调用 verify_payment_redirect
```

### 元素定位获取流程

实现每个页面对象时，必须按以下流程获取真实元素定位器：

1. **原生页面元素**：通过 ADB 导出 UI 结构
   ```bash
   adb shell uiautomator dump /sdcard/dump.xml
   adb pull /sdcard/dump.xml ./dump.xml
   ```
   解析 XML 获取 `resource-id`、`text`、`content-desc` 等属性

2. **WebView 内元素**：切换到 WEBVIEW 上下文后获取 DOM
   ```python
   driver.switch_to.context('WEBVIEW_com.huiyun.care.viewerpro')
   page_source = driver.page_source  # 获取 WebView 的 HTML DOM
   ```
   从 DOM 中提取 CSS 选择器、XPath 或 ID

3. **定位器优先级**：
   - 原生：`AppiumBy.ID` > `AppiumBy.ACCESSIBILITY_ID` > `AppiumBy.XPATH`
   - WebView：`By.ID` > `By.CSS_SELECTOR` > `By.XPATH`

4. **禁止事项**：不得凭空猜测元素定位器，所有定位器必须来自真实设备的页面结构

### 3. 测试用例组织

| 测试文件 | 测试类 | 覆盖范围 |
|----------|--------|----------|
| `tests/test_vas_entry.py` | `TestVASHomeEntry` | 首页入口可达性（金刚区 + 设备卡片） |
| `tests/test_vas_entry.py` | `TestVASMeEntry` | 我的页面入口可达性 |
| `tests/test_vas_cloud_storage.py` | `TestCloudStorage` | 设备云存储完整流程 |
| `tests/test_vas_traffic.py` | `TestTrafficRecharge` | 流量充值完整流程 |
| `tests/test_vas_sms_alarm.py` | `TestSmsAlarm` | 短信报警完整流程 |
| `tests/test_vas_smart_service.py` | `TestSmartService` | 智能服务总览 + 4子服务 |
| `tests/test_vas_offline_monitor.py` | `TestOfflineMonitor` | 离线监测完整流程 |
| `tests/test_vas_remove_ads.py` | `TestRemoveAds` | 去广告完整流程 |
| `tests/test_vas_time_album.py` | `TestTimeAlbum` | 时光相册完整流程 |
| `tests/test_vas_lifetime_cloud.py` | `TestLifetimeCloud` | 终身云存储完整流程 |
| `tests/test_vas_navigation.py` | `TestVASNavigation` | 返回导航一致性 |

### 4. 已有组件复用

- `HomePage.click_service_by_name(name)` — 金刚区入口点击
- `HomePage.click_device_cloud()` — 设备卡片云存按钮
- `MePage.click_service_traffic()` — 我的页面流量充值入口
- `MePage.click_service_sms()` — 我的页面短信报警入口
- `MePage.click_service_cloud()` — 我的页面云存储入口
- `BasePage` 的 `find_element`, `click`, `is_element_present`, `swipe`, `press_keycode` 等方法


## 数据模型

### WebView 上下文切换模型

```
状态机：
  NATIVE_APP (初始) 
    → switch_to_webview() → WEBVIEW_{package_name}
    → switch_to_native()  → NATIVE_APP

上下文列表示例：
  ['NATIVE_APP', 'WEBVIEW_com.huiyun.care.viewerpro']
```

操作规则：
- 进入增值服务页面后，先等待 WEBVIEW 上下文出现（最多10秒）
- 操作 WebView 内元素（套餐列表、支付按钮等）前必须在 WEBVIEW 上下文
- 操作原生控件（返回按钮、系统按键）前必须在 NATIVE_APP 上下文
- 从第三方支付页面返回后，需重新检测并切换到正确上下文

### 支付跳转验证模型

```
验证流程：
  1. 记录当前 Activity/包名
  2. 点击支付按钮
  3. 等待 Activity/包名变化（检测到支付宝/微信包名）
  4. 判定：跳转成功
  5. 按返回键（keycode 4）
  6. 等待回到原 APP 包名
  7. 判定：返回成功 → 测试通过

支付APP包名：
  - 支付宝: com.eg.android.AlipayGphone
  - 微信支付: com.tencent.mm
```

### 增值服务入口映射

| 服务名称 | 首页金刚区入口名 | 设备卡片入口 | 我的页面入口 |
|----------|-----------------|-------------|-------------|
| 设备云存储 | "云存储" | cloudIv 按钮 | "云存储" |
| 流量充值 | "流量充值" | — | "流量充值" |
| 短信报警 | "短信报警" | — | "短信报警" |
| 智能服务 | "智能服务" | — | — |
| 离线监测 | "离线监测" | — | — |
| 去广告 | "去广告" | — | — |
| 时光相册 | "时光相册" | — | — |
| 终身云存储 | "终身云存储" | — | — |

### 页面对象继承关系

```mermaid
classDiagram
    BasePage <|-- VASBasePage
    BasePage <|-- SmartServicePage
    VASBasePage <|-- CloudStoragePage
    VASBasePage <|-- TrafficRechargePage
    VASBasePage <|-- SmsAlarmPage
    VASBasePage <|-- ElderCarePage
    VASBasePage <|-- PetMonitorPage
    VASBasePage <|-- KitchenSafetyPage
    VASBasePage <|-- IndoorMonitorPage
    VASBasePage <|-- OfflineMonitorPage
    VASBasePage <|-- RemoveAdsPage
    VASBasePage <|-- TimeAlbumPage
    VASBasePage <|-- LifetimeCloudPage
    
    class BasePage {
        +find_element()
        +click()
        +is_element_present()
        +press_keycode()
    }
    
    class VASBasePage {
        +switch_to_webview()
        +switch_to_native()
        +get_contexts()
        +verify_payment_redirect()
        +is_page_loaded()
        +click_back()
    }
    
    class SmartServicePage {
        +click_elder_care()
        +click_pet_monitor()
        +click_kitchen_safety()
        +click_indoor_monitor()
        +is_page_loaded()
    }
```

### 测试优先级分配模型

| 测试类型 | pytest 标记 | allure severity | 说明 |
|----------|------------|-----------------|------|
| 入口可达性 | @pytest.mark.p0 | critical | 服务入口能否正常打开 |
| 页面加载验证 | @pytest.mark.p0 | critical | 页面标题和关键元素 |
| 套餐弹窗交互 | @pytest.mark.p1 | normal | 弹窗弹出/关闭 |
| 订单确认弹窗 | @pytest.mark.p1 | normal | 订单信息展示 |
| 支付跳转验证 | @pytest.mark.p1 | normal | 跳转第三方支付并返回 |
| 返回导航 | @pytest.mark.p1 | normal | 返回上一页面 |
| 边界场景 | @pytest.mark.p2 | minor | 超时、异常状态 |


## 正确性属性

*属性（Property）是在系统所有合法执行中都应成立的特征或行为——本质上是对系统应做什么的形式化陈述。属性是人类可读规格说明与机器可验证正确性保证之间的桥梁。*

### Property 1: 首页金刚区入口可达性

*对于任意*首页金刚区中的增值服务入口（云存储、流量充值、短信报警、智能服务、离线监测、去广告、时光相册、终身云存储），点击该入口后，对应的增值服务页面应在10秒内成功加载，且页面标题或关键元素与预期一致。

**Validates: Requirements 2.1**

### Property 2: WebView 页面加载验证

*对于任意*使用 WebView 渲染的增值服务页面（设备云存储、流量充值、短信报警、离线监测、去广告、时光相册、终身云存储），进入页面后切换到 WEBVIEW 上下文，应能成功获取页面标题且关键内容元素可见。

**Validates: Requirements 4.1, 5.1, 6.1, 8.1, 10.1, 11.1**

### Property 3: 套餐选择后弹窗弹出且包含正确内容

*对于任意*带套餐选择功能的增值服务页面（设备云存储、短信报警、老人看护、宠物监测、厨房安全、室内外监测、离线监测、去广告、时光相册），选择套餐后应弹出确认弹窗，且弹窗中应包含套餐信息和确认/支付按钮。

**Validates: Requirements 4.2, 4.3, 6.2, 7.4, 7.7, 7.10, 7.13, 8.2, 8.3, 9.2, 9.3, 10.2, 10.3**

### Property 4: 弹窗关闭后保持当前页面

*对于任意*增值服务弹窗（套餐弹窗或订单确认弹窗），关闭弹窗后，弹窗应消失，且页面应保持在当前增值服务页面不发生跳转。

**Validates: Requirements 4.5, 6.4, 8.5, 9.5, 10.5, 12.2, 12.3**

### Property 5: 支付跳转与返回验证

*对于任意*带支付功能的增值服务页面，点击支付按钮后，应检测到当前 Activity 或包名发生变化（跳转到支付宝或微信支付页面），按返回键后应成功回到原增值服务页面，且页面上下文（NATIVE_APP 或 WEBVIEW）恢复正确。

**Validates: Requirements 1.1.4, 1.1.6, 4.4, 5.4, 6.3, 7.5, 7.8, 7.11, 7.14, 8.4, 9.4, 10.4, 11.3**

### Property 6: 返回导航一致性

*对于任意*增值服务页面，点击返回按钮后，应正确返回到上一级页面（首页、我的页面或智能服务总览页面），且上一级页面的关键元素可见。

**Validates: Requirements 5.5, 6.5, 8.6, 10.6, 11.4, 12.1**

### Property 7: 智能服务子项入口可达性

*对于任意*智能服务子项（老人看护、宠物监测、厨房安全、室内外监测），从智能服务总览页面点击对应入口后，子服务页面应成功加载，且页面标题或关键元素与预期一致。

**Validates: Requirements 7.3, 7.6, 7.9, 7.12**

### Property 8: 测试隔离性——返回入口页面

*对于任意*增值服务入口测试，执行完毕后应能成功返回到入口所在页面（首页或我的页面），确保后续测试的起始状态正确。

**Validates: Requirements 2.4, 3.4, 7.15**

## 错误处理

### 页面加载超时

- 所有页面加载操作使用 `WebDriverWait` 显式等待，默认超时10秒
- 超时后通过 `allure.attach` 附加当前页面截图和 `page_source`
- 使用 `pytest.fail()` 明确标记失败原因

### WebView 上下文切换失败

- `switch_to_webview()` 在超时（10秒）内未找到 WEBVIEW 上下文时，记录当前可用上下文列表
- **关键处理流程**：若获取不到 WEBVIEW 上下文，说明该页面的 Android 代码未开启 WebView 调试（`WebView.setWebContentsDebuggingEnabled(true)`）。此时测试应：
  1. 打印明确的错误信息，指出是哪个具体页面（如「设备云存储页面」「流量充值页面」等）获取不到 WEBVIEW 上下文
  2. 使用 `pytest.skip()` 跳过该页面的 WebView 相关测试（而非标记失败），并在 skip 原因中注明页面名称
  3. 通知用户去修改对应页面的 Android 代码开启 WebView 调试
  4. 用户修改 Android 代码后通知重新运行，再补充/更新该页面的元素定位器和测试代码
- 测试用例捕获异常后附加调试信息（contexts 列表、当前 Activity）

### 支付跳转检测失败

- 点击支付按钮后，若5秒内未检测到 Activity/包名变化，标记为支付跳转失败
- 不在第三方支付页面执行截图操作（第三方支付页面禁止截图）
- 从第三方支付页面返回失败时，使用 `driver.press_keycode(4)` 多次尝试返回（最多3次）

### 弹窗检测失败

- 套餐弹窗和订单确认弹窗使用 `is_element_present` 检测，超时3秒
- 弹窗未出现时附加截图并标记失败

### 元素定位失败

- 所有元素操作通过 `BasePage.find_element` 统一处理 `TimeoutException`
- WebView 内元素定位失败时，先检查当前上下文是否正确

## 测试策略

### 双重测试方法

本项目采用单元测试（示例测试）与属性测试（参数化测试）相结合的策略：

**单元测试（示例测试）**：
- 验证具体入口的可达性（如：我的页面 → 流量充值）
- 验证特定服务的页面内容（如：智能服务总览包含4个子服务入口）
- 验证边界场景（如：页面加载超时处理）

**属性测试（参数化测试）**：
- 使用 `pytest.mark.parametrize` 实现参数化，覆盖所有增值服务的通用属性
- 每个属性测试通过参数化遍历所有适用的服务模块
- 最低100次迭代要求：由于本项目是UI自动化测试（非纯函数测试），参数化覆盖所有服务入口组合即满足覆盖要求

**属性测试库选择**：
- 使用 `pytest.mark.parametrize` 作为参数化测试工具（pytest 内置）
- 对于需要随机化输入的场景（如套餐选择索引），使用 `hypothesis` 库生成随机参数
- 安装：`pip install hypothesis`

**属性测试标注规范**：
- 每个属性测试必须通过注释引用设计文档中的属性编号
- 标注格式：`# Feature: value-added-services-test, Property {number}: {property_text}`

### 测试用例与属性映射

| 属性 | 测试实现方式 | 参数化维度 |
|------|-------------|-----------|
| Property 1: 首页金刚区入口可达性 | `@parametrize("service_name", [...])` | 8个服务名称 |
| Property 2: WebView页面加载验证 | `@parametrize("page_class, expected_title", [...])` | 7个WebView页面 |
| Property 3: 套餐弹窗验证 | `@parametrize("page_class", [...])` | 9个带套餐的页面 |
| Property 4: 弹窗关闭验证 | `@parametrize("page_class, dialog_type", [...])` | 所有弹窗类型 |
| Property 5: 支付跳转验证 | `@parametrize("page_class", [...])` | 所有带支付的页面 |
| Property 6: 返回导航一致性 | `@parametrize("page_class, parent_page", [...])` | 所有服务页面 |
| Property 7: 智能服务子项入口 | `@parametrize("sub_service", [...])` | 4个子服务 |
| Property 8: 测试隔离性 | 每个测试用例的 teardown 逻辑 | — |

### pytest 标记新增

需在 `pytest.ini` 中新增标记：

```ini
markers =
    vas: 增值服务模块测试
    webview: 涉及WebView上下文切换的测试
    payment: 涉及支付跳转验证的测试
```

### 测试数据

在 `data/test_data.json` 中新增增值服务测试数据：

```json
{
  "vas_services": {
    "home_entry": ["云存储", "流量充值", "短信报警", "智能服务", "离线监测", "去广告", "时光相册", "终身云存储"],
    "me_entry": ["流量充值", "短信报警", "云存储"],
    "smart_sub_services": ["老人看护", "宠物监测", "厨房安全", "室内外监测"],
    "payment_packages": ["com.eg.android.AlipayGphone", "com.tencent.mm"]
  }
}
```
