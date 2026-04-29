# 牵心 Pro App 自动化测试 - 分模块实施路线图

> 目标：基于 WorkBuddy 搭建的 Appium 框架，完成牵心 Pro App 功能自动化  
> 团队规模：4 人并行开发  
> 当前状态：框架已搭建，个人中心模块（12 用例）已完成

---

## 📊 当前完成状态

| 模块 | 状态 | 用例数 | 负责人 | 文件 |
|------|------|--------|--------|------|
| 个人中心 (Me) | ✅ 已完成 | 12 | - | `test_me.py` |
| 登录/注册 (Login/Register) | 🟡 部分完成 | - | - | `test_login.py`, `test_email_register.py` |
| 首页/设备 (Home/Device) | ⬜ 待开发 | - | 待分配 | - |
| 消息/通知 (Message) | ⬜ 待开发 | - | 待分配 | - |
| 云服务/存储 (Cloud) | ⬜ 待开发 | - | 待分配 | - |
| 设置/系统 (Settings) | ⬜ 待开发 | - | 待分配 | - |

**已完成用例：12 个**  
**预估总用例：60-80 个**

---

## 🗺️ 四阶段实施路线图

### Phase 1: 框架完善与基础模块（第 1-2 周）

**目标**：完善框架基础设施，完成登录注册模块

| 任务 | 负责人 | 产出 | 验收标准 |
|------|--------|------|----------|
| 完善登录模块测试用例 | 成员 A | `test_login.py` | 覆盖账号/密码/验证码登录 |
| 完善邮箱注册模块 | 成员 A | `test_email_register.py` | 覆盖正常/异常注册流程 |
| 封装通用工具类 | 成员 B | `utils/` 增强 | 添加滑动、弹窗处理、等待封装 |
| 补充首页 Page Object | 成员 B | `home_page.py` | 设备列表、底部导航封装 |
| 搭建 CI/CD 流水线 | 成员 C | `.github/workflows/` | GitHub Actions 定时执行 |
| 编写测试数据管理 | 成员 D | `data/test_data.json` | 多环境测试数据配置 |

**里程碑**：登录注册流程 100% 覆盖，框架稳定性验证通过

---

### Phase 2: 核心功能模块（第 3-4 周）

**目标**：完成首页、设备管理、消息通知等核心模块

| 任务 | 负责人 | 产出 | 用例预估 |
|------|--------|------|----------|
| 首页模块测试 | 成员 A | `test_home.py` | 15-20 用例 |
| 设备管理模块 | 成员 B | `test_device.py` | 15-20 用例 |
| 消息通知模块 | 成员 C | `test_message.py` | 10-15 用例 |
| 云服务模块 | 成员 D | `test_cloud.py` | 10-15 用例 |

**模块详情**：

#### 2.1 首页模块 (test_home.py)
- 设备列表展示
- 添加设备流程
- 设备在线/离线状态
- 实时预览入口
- 底部导航切换

#### 2.2 设备管理模块 (test_device.py)
- 设备设置
- 录像回放
- 云存储开通
- 分享设备
- 删除设备

#### 2.3 消息通知模块 (test_message.py)
- 消息列表
- 告警消息
- 系统通知
- 消息设置

#### 2.4 云服务模块 (test_cloud.py)
- 云存储套餐
- 购买流程
- 录像管理
- 云回放

**里程碑**：核心功能覆盖率 80%，每日自动化执行稳定

---

### Phase 3: 高级功能与回归套件（第 5-6 周）

**目标**：完成设置、系统功能，建立回归测试套件

| 任务 | 负责人 | 产出 | 用例预估 |
|------|--------|------|----------|
| 设置模块测试 | 成员 A | `test_settings.py` | 10-15 用例 |
| 系统功能测试 | 成员 B | `test_system.py` | 8-10 用例 |
| 端到端流程测试 | 成员 C | `test_e2e_flows.py` | 5-8 用例 |
| 异常场景测试 | 成员 D | `test_exception.py` | 8-10 用例 |

**回归测试套件**：
```
tests/
├── regression/
│   ├── test_smoke.py          # 冒烟测试（30 分钟）
│   ├── test_regression.py      # 全量回归（2 小时）
│   └── test_critical.py        # 关键路径（15 分钟）
```

**里程碑**：完整回归套件可用，执行时间 < 2 小时

---

### Phase 4: 优化与维护（持续）

**目标**：提升稳定性、覆盖率，建立长期维护机制

| 任务 | 频率 | 负责人 |
|------|------|--------|
| 用例维护与更新 | 每迭代 | 全员 |
| 失败用例分析 | 每日 | 轮值 |
| 覆盖率统计 | 每周 | 成员 A |
| 性能基准测试 | 每月 | 成员 B |
| 新功能自动化 | 随开发 | 对应成员 |

---

## 👥 团队分工建议

### 成员 A - 核心业务流程专家
- 负责：登录、首页、端到端流程
- 技能要求：熟悉业务逻辑，擅长流程设计

### 成员 B - 设备与云服务专家
- 负责：设备管理、云服务、系统功能
- 技能要求：熟悉设备相关功能，擅长复杂交互

### 成员 C - 框架与 CI/CD 专家
- 负责：框架优化、消息通知、CI/CD
- 技能要求：熟悉 pytest/Appium，擅长工程化

### 成员 D - 数据与异常场景专家
- 负责：测试数据、设置模块、异常测试
- 技能要求：擅长边界值、异常场景设计

---

## 📁 项目结构规划

```
app-automation/
├── pages/                      # 页面对象模型
│   ├── base_page.py            # 基础页面类 ✅
│   ├── login_page.py           # 登录页 ✅
│   ├── register_page.py        # 注册页 ✅
│   ├── home_page.py            # 首页 🟡
│   ├── me_page.py              # 个人中心 ✅
│   ├── device_page.py          # 设备管理 ⬜
│   ├── message_page.py         # 消息通知 ⬜
│   ├── cloud_page.py           # 云服务 ⬜
│   └── settings_page.py        # 设置 ⬜
│
├── tests/                      # 测试用例
│   ├── conftest.py             # pytest fixtures ✅
│   ├── test_login.py           # 登录测试 🟡
│   ├── test_email_register.py  # 邮箱注册 🟡
│   ├── test_me.py              # 个人中心 ✅
│   ├── test_home.py            # 首页 ⬜
│   ├── test_device.py          # 设备管理 ⬜
│   ├── test_message.py         # 消息通知 ⬜
│   ├── test_cloud.py           # 云服务 ⬜
│   ├── test_settings.py        # 设置 ⬜
│   ├── test_system.py          # 系统功能 ⬜
│   ├── test_e2e_flows.py       # 端到端流程 ⬜
│   ├── test_exception.py       # 异常场景 ⬜
│   └── regression/             # 回归套件 ⬜
│       ├── test_smoke.py
│       ├── test_regression.py
│       └── test_critical.py
│
├── utils/                      # 工具类
│   ├── driver_factory.py       # 驱动工厂 ✅
│   ├── element_helper.py       # 元素操作 ⬜
│   ├── screenshot.py           # 截图工具 ⬜
│   └── logger.py               # 日志工具 ⬜
│
├── data/                       # 测试数据
│   ├── test_data.json          # 测试数据集 ⬜
│   └── users.csv               # 用户数据 ⬜
│
├── config/                     # 配置文件
│   └── settings.py             # 全局设置 ✅
│
├── reports/                    # 测试报告 ✅
├── .github/workflows/          # CI/CD ⬜
└── requirements.txt            # 依赖 ✅
```

---

## 🎯 关键交付物时间表

| 周次 | 交付物 | 验收标准 |
|------|--------|----------|
| W1 | 登录注册模块 + 工具增强 | 用例通过率 > 95% |
| W2 | 首页模块 + CI/CD 搭建 | 每日定时执行成功 |
| W3 | 设备管理 + 消息通知 | 核心功能覆盖 60% |
| W4 | 云服务 + 设置模块 | 核心功能覆盖 80% |
| W5 | 端到端 + 异常测试 | 全量用例 > 60 个 |
| W6 | 回归套件 + 文档 | 执行时间 < 2 小时 |

---

## 🚀 快速启动命令

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动 Appium
appium

# 3. 运行单模块测试
pytest tests/test_me.py -v

# 4. 运行冒烟测试
pytest tests/ -m smoke -v

# 5. 生成 Allure 报告
pytest tests/ --alluredir=./reports/allure-results
allure generate ./reports/allure-results -o ./reports/allure-report --clean
allure open ./reports/allure-report

# 6. 并行执行（4 进程）
pytest tests/ -n 4
```

---

## 📈 成功指标

| 指标 | 目标值 | 当前值 |
|------|--------|--------|
| 用例总数 | 60-80 | 12 |
| 用例通过率 | > 95% | - |
| 代码覆盖率 | > 70% | - |
| 执行时间 | < 2 小时 | - |
| 每日执行稳定性 | > 98% | - |

---

*路线图版本: v1.0*  
*创建时间: 2026-03-30*  
*下次评审: 2026-04-06*
