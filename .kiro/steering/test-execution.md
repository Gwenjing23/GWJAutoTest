---
inclusion: always
---

# 执行自动化测试流程

## 前置条件

运行测试前必须确保：
1. Appium Server 已启动（默认端口 4723）
2. 测试设备已通过 USB 连接且 ADB 可识别
3. 牵心 Pro APP 已安装在设备上
4. 虚拟环境已激活

## 测试执行命令

### 使用脚本运行（推荐）

```bash
# 运行所有测试
scripts\run_tests.bat

# 运行指定模块
scripts\run_tests.bat modules/me/

# 按标记过滤
scripts\run_tests.bat -m smoke        # 冒烟测试
scripts\run_tests.bat -m p0           # P0 必测用例
scripts\run_tests.bat -m regression   # 回归测试

# 运行并生成报告
scripts\run_tests.bat -m p0 -r
```

### 使用 pytest 直接运行

```bash
# 激活虚拟环境
venv\Scripts\activate

# 运行全部测试
pytest -v

# 运行指定测试文件
pytest tests/test_login.py -v

# 运行指定测试类
pytest tests/test_me.py::TestMePageEntry -v

# 运行单个用例
pytest tests/test_me.py::TestMePageEntry::test_001_click_me_tab -v

# 按标记运行
pytest -m smoke -v
pytest -m p0 -v
pytest -m "p0 and smoke" -v

# 遇错即停
pytest -x -v

# 详细错误信息
pytest --tb=long -v

# 并行执行（需 pytest-xdist）
pytest -n 4 -v

# 失败重试
pytest --reruns 2 --reruns-delay 5 -v
```

## 测试报告

### Allure 报告生成

```bash
# 方式一：一键脚本
scripts\generate_report.bat

# 方式二：手动生成
pytest --alluredir=./reports/allure-results -v
allure generate ./reports/allure-results -o ./reports/allure-report --clean
allure open ./reports/allure-report
```

### HTML 报告

pytest 默认已配置 `--html=./reports/report.html --self-contained-html`，运行后自动生成。

## conftest.py 测试流程说明

`tests/conftest.py` 中的 driver fixture（scope=session）执行流程：

1. `prepare_app_state()`：通过 ADB 强制停止并重启 APP
2. 等待 APP 启动页完成（约 8 秒）
3. 循环检测并处理隐私弹窗（最多 5 次）
4. 创建 Appium session（`no_reset=True`，不重启 APP，只接管当前运行状态）
5. 设置隐式等待 10 秒
6. 测试结束后自动 `driver.quit()`

关键配置：
- `scope="session"`：整个测试会话共享一个 driver，不重启 APP
- `no_reset=True`：不清除 APP 数据
- `new_command_timeout=300`：命令超时 5 分钟
- `unicode_keyboard=True`：支持中文输入

## 测试用例组织

### 目录结构

```
tests/
├── conftest.py              # pytest fixtures（driver、hooks）
├── test_login.py            # 登录注册模块（正向 + 异向）
├── test_home.py             # 首页列表模块
├── test_me.py               # 个人中心模块
├── test_email_register.py   # 邮箱注册模块
└── __init__.py
```

### 用例优先级标记

| 标记 | 含义 | 使用场景 |
|------|------|----------|
| `@pytest.mark.p0` / `@pytest.mark.P0` | 必测 | 核心功能，阻塞发布 |
| `@pytest.mark.p1` / `@pytest.mark.P1` | 重要 | 正常流程覆盖 |
| `@pytest.mark.p2` / `@pytest.mark.P2` | 一般 | 异常场景、边界条件 |
| `@pytest.mark.smoke` | 冒烟测试 | 每次构建必跑 |
| `@pytest.mark.regression` | 回归测试 | 版本发布前全量回归 |
| `@pytest.mark.xfail` | 预期失败 | 边界值待产品确认 |

### 用例编写模板

每个测试用例应遵循以下结构：

```python
@allure.feature("模块名")
@allure.story("子功能")
class TestXxx:

    @allure.title("用例标题")
    @allure.description("详细描述")
    @allure.severity("critical")
    @pytest.mark.p0
    @pytest.mark.smoke
    def test_001_xxx(self, driver):
        """
        测试步骤：
        1. xxx
        2. xxx
        预期结果：
        - xxx
        """
        with allure.step("步骤1: 描述"):
            # 操作
            pass
        with allure.step("步骤2: 验证"):
            assert condition, "失败信息"
            allure.attach(driver.get_screenshot_as_png(), "截图", allure.attachment_type.PNG)
```

## 调试技巧

```bash
# 进入 PDB 调试
pytest --pdb -v

# 打印当前页面源码（在用例中）
print(driver.page_source)

# 导出页面 UI 结构
adb shell uiautomator dump /sdcard/dump.xml
adb pull /sdcard/dump.xml ./dump.xml

# 查看 Appium 详细日志
appium --log-level debug
```

## 常见运行问题

| 问题 | 解决方案 |
|------|----------|
| `TimeoutException` | 检查元素定位是否正确，增加等待时间 |
| `NoSuchElementException` | 使用 `driver.page_source` 确认元素存在 |
| 用例不稳定 | 用 `WebDriverWait` 替代 `time.sleep` |
| 端口 4723 被占用 | `netstat -ano \| findstr 4723` 后 kill 进程 |
| 设备未连接 | `adb kill-server; adb start-server; adb devices` |
