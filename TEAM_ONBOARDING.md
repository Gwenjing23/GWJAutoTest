# 牵心 Pro 自动化测试 - 团队接入指南

> 目标：让新成员 30 分钟内完成环境搭建，开始编写测试用例

---

## 📦 一、框架交付包结构

```
qianxin-automation-framework/
├── 📁 framework/                    # 框架核心（只读，一般不修改）
│   ├── config/
│   │   ├── capabilities.py          # 设备能力配置
│   │   └── settings.py              # 全局设置
│   ├── utils/
│   │   ├── driver_factory.py        # 驱动工厂
│   │   ├── element_helper.py        # 元素操作封装
│   │   ├── screenshot.py            # 截图工具
│   │   └── logger.py                # 日志工具
│   ├── pages/
│   │   └── base_page.py             # 基础页面类
│   └── conftest.py                  # pytest fixtures（核心配置）
│
├── 📁 modules/                      # 模块开发区（各成员负责）
│   ├── login/                       # 成员 A
│   │   ├── login_page.py
│   │   └── test_login.py
│   ├── home/                        # 成员 B
│   │   ├── home_page.py
│   │   └── test_home.py
│   ├── me/                          # 已完成 ✅
│   │   ├── me_page.py
│   │   └── test_me.py
│   └── ...
│
├── 📁 data/                         # 测试数据
│   ├── test_data.json
│   └── users.csv
│
├── 📁 reports/                      # 测试报告输出
├── 📁 docs/                         # 文档
│   ├── 01-环境搭建.md
│   ├── 02-快速开始.md
│   ├── 03-编写用例规范.md
│   ├── 04-常见问题.md
│   └── 05-API参考.md
│
├── 📁 scripts/                      # 一键脚本
│   ├── setup.bat                    # Windows 环境初始化
│   ├── setup.sh                     # Mac/Linux 环境初始化
│   ├── run_tests.bat                # 运行测试
│   └── start_appium.bat             # 启动 Appium
│
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## 🚀 二、新成员接入流程（3 步走）

### Step 1: 获取代码（2 分钟）

```bash
# 方式 1: Git 克隆（推荐）
git clone <仓库地址> qianxin-automation
cd qianxin-automation

# 方式 2: 直接复制框架包
# 解压 qianxin-automation-framework.zip 到本地
```

### Step 2: 一键环境初始化（10 分钟）

**Windows 用户：**
```bash
# 双击运行或命令行执行
scripts\setup.bat
```

**Mac/Linux 用户：**
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

脚本会自动完成：
- ✅ 检查 Python 版本（需 3.8+）
- ✅ 创建虚拟环境
- ✅ 安装依赖（requirements.txt）
- ✅ 检查 Appium 安装
- ✅ 检查 ADB 连接
- ✅ 创建本地配置文件

### Step 3: 验证环境（5 分钟）

```bash
# 1. 检查设备连接
adb devices

# 2. 启动 Appium（新终端）
appium

# 3. 运行示例测试
pytest modules/me/test_me.py::TestMePageEntry::test_001_click_me_tab -v
```

看到 `PASSED` 即表示环境搭建成功！

---

## 📝 三、分工开发指南

### 3.1 领取任务

| 成员 | 负责模块 | 分支名 | 示例用例文件 |
|------|----------|--------|--------------|
| 成员 A | 登录/注册 | `feature/login` | `modules/login/` |
| 成员 B | 首页/设备 | `feature/home` | `modules/home/` |
| 成员 C | 消息/云服务 | `feature/message` | `modules/message/` |
| 成员 D | 设置/系统 | `feature/settings` | `modules/settings/` |

### 3.2 开发流程

```
1. 创建分支
   git checkout -b feature/xxx

2. 复制模板
   cp -r modules/template modules/xxx

3. 编写 Page Object
   modules/xxx/xxx_page.py

4. 编写测试用例
   modules/xxx/test_xxx.py

5. 本地调试
   pytest modules/xxx/test_xxx.py -v

6. 提交代码
   git add .
   git commit -m "feat: add xxx module automation"
   git push origin feature/xxx
```

### 3.3 模块模板（直接复制使用）

**模板文件：`modules/template/`**

```python
# template_page.py
"""
XXX 模块页面对象
"""
from appium.webdriver.common.appiumby import AppiumBy
from framework.pages.base_page import BasePage


class TemplatePage(BasePage):
    """XXX 页面"""
    
    # ═══════════════════════════════════════════════════
    # 元素定位器（按页面区域分组）
    # ═══════════════════════════════════════════════════
    
    # 顶部区域
    HEADER_TITLE = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/xxx")
    
    # 内容区域
    CONTENT_LIST = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/xxx")
    
    # 底部区域
    BOTTOM_NAV = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/xxx")
    
    # ═══════════════════════════════════════════════════
    # 页面操作
    # ═══════════════════════════════════════════════════
    
    def click_xxx(self):
        """点击 XXX"""
        self.click(self.HEADER_TITLE)
        return self
    
    def get_xxx_text(self):
        """获取 XXX 文本"""
        return self.get_text(self.HEADER_TITLE)
```

```python
# test_template.py
"""
XXX 模块自动化测试
"""
import pytest
import allure
from modules.template.template_page import TemplatePage


@allure.feature("XXX模块")
@allure.story("01-页面入口")
class TestXXXPageEntry:
    
    @allure.title("进入 XXX 页面")
    @pytest.mark.p0
    def test_001_enter_page(self, driver):
        """测试进入 XXX 页面"""
        page = TemplatePage(driver)
        # TODO: 实现进入页面的逻辑
        allure.attach(driver.get_screenshot_as_png(), "页面截图", allure.attachment_type.PNG)
```

---

## 🔧 四、常用命令速查

### 4.1 运行测试

```bash
# 运行单个用例
pytest modules/me/test_me.py::TestMePageEntry::test_001_click_me_tab -v

# 运行单个模块
pytest modules/me/ -v

# 运行冒烟测试
pytest -m smoke -v

# 运行 P0 用例
pytest -m p0 -v

# 并行执行（需安装 pytest-xdist）
pytest -n 4

# 失败重试
pytest --reruns 2

# 生成报告
pytest --alluredir=./reports/allure-results
```

### 4.2 查看报告

```bash
# 生成并打开 Allure 报告
scripts\generate_report.bat    # Windows
./scripts/generate_report.sh   # Mac/Linux
```

### 4.3 调试技巧

```bash
# 查看元素层级
adb shell uiautomator dump /sdcard/dump.xml
adb pull /sdcard/dump.xml ./dump.xml

# 实时查看页面
# 使用 Appium Inspector 或 Android Studio Layout Inspector
```

---

## 📋 五、开发规范

### 5.1 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 页面类 | `XxxPage` | `LoginPage`, `HomePage` |
| 测试类 | `TestXxx` | `TestLogin`, `TestHome` |
| 测试方法 | `test_xxx` | `test_login_success` |
| 元素定位器 | 大写下划线 | `LOGIN_BUTTON` |
| 分支名 | `feature/xxx` | `feature/login` |

### 5.2 用例编写规范

```python
@allure.feature("模块名")           # 大模块
@allure.story("01-子功能")          # 子功能
class TestXxx:
    
    @allure.title("用例描述")       # 用例标题
    @allure.description("详细描述")  # 详细描述（可选）
    @allure.severity("critical")     # 严重程度: critical/normal/minor
    @pytest.mark.p0                  # 优先级: p0/p1/p2
    @pytest.mark.smoke               # 标签: smoke/regression
    def test_001_xxx(self, driver):   # 编号+描述
        """测试步骤和预期结果文档化"""
        # 1. 准备数据
        # 2. 执行操作
        # 3. 验证结果
        pass
```

### 5.3 元素定位优先级

```python
# 1. 优先使用 ID（最稳定）
LOGIN_BUTTON = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/login_btn")

# 2. 其次使用 Accessibility ID
LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "登录按钮")

# 3. 最后使用 XPath（避免深层层级）
LOGIN_BUTTON = (AppiumBy.XPATH, "//*[@text='登录']")
```

---

## ❓ 六、常见问题

### Q1: 设备连接失败
```bash
# 检查设备是否连接
adb devices

# 如果没有显示设备
# 1. 检查 USB 调试是否开启
# 2. 检查数据线是否正常
# 3. 重新插拔设备
adb kill-server
adb start-server
```

### Q2: Appium 启动失败
```bash
# 检查 Appium 是否安装
appium --version

# 检查驱动是否安装
appium driver list

# 如果没有 uiautomator2
appium driver install uiautomator2
```

### Q3: 元素定位不到
```bash
# 1. 检查页面是否加载完成（增加等待）
# 2. 检查定位器是否正确
# 3. 使用 uiautomator dump 查看当前页面结构
# 4. 检查是否有弹窗遮挡
```

### Q4: 用例运行超时
```bash
# 在 conftest.py 中调整超时时间
# 或单独设置某个用例的超时
@pytest.mark.timeout(300)  # 5分钟
```

---

## 📞 七、支持渠道

| 问题类型 | 联系方式 |
|----------|----------|
| 环境问题 | 查看 `docs/04-常见问题.md` |
| 框架问题 | @框架负责人 |
| 业务问题 | @对应模块负责人 |
| 紧急问题 | 微信群/飞书群 |

---

## ✅ 八、Checklist（新成员自检）

- [ ] 代码已克隆/解压到本地
- [ ] `scripts/setup.bat` 执行成功
- [ ] `adb devices` 能看到设备
- [ ] `appium` 能正常启动
- [ ] 运行 `test_me.py` 第一个用例通过
- [ ] 能生成 Allure 报告
- [ ] 已创建自己的开发分支
- [ ] 已阅读 `docs/03-编写用例规范.md`

**全部勾选完成 = 可以开始开发了！**

---

*文档版本: v1.0*  
*更新日期: 2026-03-30*
