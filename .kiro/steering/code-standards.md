---
inclusion: always
---

# 代码规范与包管理

## 项目概述

本项目是「牵心 Pro App」移动端自动化测试框架，基于 Appium + Python + pytest + Allure 构建。
目标 APP 包名：`com.huiyun.care.viewerpro`，默认测试设备：Google Pixel 8a（Android 16，UDID: 45141JEKB06370）。

## 项目结构规范

```
qianxin-automation/
├── config/             # 全局配置（Settings 类、环境变量）
├── utils/              # 框架工具类（BasePage、DriverFactory）
├── pages/              # 页面对象（Page Object）
├── tests/              # 测试用例 + conftest.py
├── modules/            # 模块化开发区（各成员独立目录）
│   └── template/       # 模块模板（复制即用）
├── data/               # 测试数据（JSON 格式）
├── scripts/            # 一键脚本（setup/run/check/report）
├── reports/            # 测试报告输出（Allure + HTML）
└── docs/               # 项目文档
```

- `utils/` 和 `config/` 为框架核心，非必要不修改
- 各成员在 `modules/` 下独立目录开发，避免冲突
- 测试用例统一放在 `tests/` 目录

## Page Object 规范

### 文件命名

| 类型 | 命名规则 | 示例 |
|------|----------|------|
| 页面文件 | `xxx_page.py` | `login_page.py` |
| 测试文件 | `test_xxx.py` | `test_login.py` |
| 数据文件 | `xxx_data.json` | `login_data.json` |

### 页面类结构

```python
"""
模块名 - 页面描述
"""
from appium.webdriver.common.appiumby import AppiumBy
from utils.base_page import BasePage

class XxxPage(BasePage):
    """页面说明，含页面路径"""

    # ===== 元素定位器（按区域分组） =====
    # 优先使用 ID > ACCESSIBILITY_ID > XPATH（避免深层嵌套）
    _ELEMENT_NAME = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/xxx")

    # ===== 页面操作方法 =====
    # 点击: click_xxx()  输入: input_xxx()  获取: get_xxx()
    # 检查: is_xxx()     等待: wait_for_xxx()
    def click_xxx(self):
        """操作说明"""
        self.click(self._ELEMENT_NAME)
        return self
```

### 元素定位优先级

1. `AppiumBy.ID`（最稳定）
2. `AppiumBy.ACCESSIBILITY_ID`
3. `AppiumBy.XPATH`（仅用简短表达式如 `//*[@text='xxx']`）
4. 禁止使用坐标定位（`driver.tap`）

### 方法命名规范

- 点击操作：`click_xxx()`
- 输入操作：`input_xxx()` / `send_keys()`
- 获取操作：`get_xxx()`
- 检查操作：`is_xxx()` / `has_xxx()`
- 等待操作：`wait_for_xxx()`

## 测试用例规范

### 装饰器（必须）

```python
@allure.feature("模块名")       # 功能模块
@allure.story("子功能")          # 子功能
@allure.title("用例标题")        # 用例标题
@allure.severity("critical")    # 严重程度: critical / normal / minor
@pytest.mark.p0                 # 优先级: p0（必测）/ p1（重要）/ p2（一般）
@pytest.mark.smoke              # 可选: smoke / regression
```

### 断言规范

```python
# 必须带错误信息
assert page.is_login_success(), "登录后未跳转到首页"
assert page.get_title() == "首页", f"页面标题错误，实际为: {page.get_title()}"
```

### 截图规范

- 关键步骤必须截图：`allure.attach(driver.get_screenshot_as_png(), "描述", allure.attachment_type.PNG)`
- 失败自动截图已在 `conftest.py` 中配置

### 等待规范

- 禁止使用 `time.sleep()` 做固定等待（调试除外）
- 使用 `WebDriverWait` 显式等待
- 默认隐式等待 10 秒（`conftest.py` 已配置）

## 包管理规范

### 依赖文件

所有 Python 依赖在 `requirements.txt` 中管理，核心依赖：

```
appium-python-client>=2.11.0
selenium>=4.15.0
pytest>=7.4.0
pytest-html>=4.1.0
pytest-xdist>=3.3.0
pytest-rerunfailures>=12.0
pytest-ordering>=0.6
allure-pytest>=2.13.0
PyYAML>=6.0.1
python-dotenv>=1.0.0
requests>=2.31.0
Pillow>=10.0.0
loguru>=0.7.0
```

### 安装依赖

```bash
# 使用清华镜像加速
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 新增依赖

- 新增第三方库后必须更新 `requirements.txt`
- 使用 `pip freeze > requirements.txt` 或手动添加并指定最低版本

### 虚拟环境

- 项目使用 `venv` 虚拟环境，目录为项目根下的 `venv/`
- 激活方式：`venv\Scripts\activate`（Windows）/ `source venv/bin/activate`（Mac/Linux）

## pytest 配置

`pytest.ini` 已配置：
- 测试目录：`tests/`
- 文件匹配：`test_*.py`
- 类匹配：`Test*`
- 方法匹配：`test_*`
- 标记：`smoke` / `regression` / `p0` / `p1` / `p2` / `P0` / `P1` / `P2` / `xfail`
- 报告输出：`--alluredir=./reports/allure-results` + `--html=./reports/report.html`

## Git 分支规范

| 分支类型 | 命名 | 示例 |
|---------|------|------|
| 主分支 | `main` | main |
| 功能分支 | `feature/模块名` | feature/login |
| 修复分支 | `fix/问题描述` | fix/timeout-issue |

- 每人只修改自己 `modules/` 下的目录
- 修改公共文件（`conftest.py`、`pytest.ini`）前需通知团队

## 代码提交前自检

- [ ] 代码符合 PEP8 规范
- [ ] 所有用例本地运行通过
- [ ] 没有硬编码等待时间
- [ ] 元素定位使用稳定定位器
- [ ] 关键步骤有截图
- [ ] 断言有明确错误信息
- [ ] 没有敏感信息（密码、密钥等）
- [ ] 新增依赖已更新 requirements.txt
