# 牵心 Pro App 自动化测试框架

> 基于 Appium + Python + pytest 的移动端自动化测试框架

---

## 🚀 快速开始（5 分钟上手）

### 1. 获取代码

```bash
git clone <仓库地址> qianxin-automation
cd qianxin-automation
```

### 2. 一键环境初始化

```bash
# Windows
scripts\setup.bat

# Mac/Linux
./scripts/setup.sh
```

### 3. 启动测试

```bash
# 终端 1: 启动 Appium
appium

# 终端 2: 运行测试
scripts\run_tests.bat modules/me/
```

---

## 📁 项目结构

```
qianxin-automation/
├── framework/              # 框架核心（只读）
│   ├── config/            # 配置
│   ├── utils/             # 工具类
│   ├── pages/             # 基础页面
│   └── conftest.py        # pytest 配置
│
├── modules/               # 模块开发（你的工作区）
│   ├── template/          # 模块模板
│   ├── me/                # 个人中心（已完成 ✅）
│   ├── login/             # 登录模块
│   └── ...                # 其他模块
│
├── docs/                  # 文档
│   ├── 01-环境搭建.md
│   ├── 02-快速开始.md
│   ├── 03-编写用例规范.md
│   └── 04-常见问题.md
│
├── scripts/               # 一键脚本
│   ├── setup.bat          # 环境初始化
│   ├── run_tests.bat      # 运行测试
│   └── generate_report.bat # 生成报告
│
├── data/                  # 测试数据
├── reports/               # 测试报告
└── requirements.txt       # 依赖
```

---

## 👥 团队分工

| 成员 | 负责模块 | 分支名 |
|------|----------|--------|
| 成员 A | 登录/注册 | `feature/login` |
| 成员 B | 首页/设备 | `feature/home` |
| 成员 C | 消息/云服务 | `feature/message` |
| 成员 D | 设置/系统 | `feature/settings` |

---

## 📝 开发流程

```bash
# 1. 创建分支
git checkout -b feature/xxx

# 2. 复制模板
cp -r modules/template modules/xxx

# 3. 编写代码
# - modules/xxx/xxx_page.py    # 页面对象
# - modules/xxx/test_xxx.py    # 测试用例

# 4. 本地调试
pytest modules/xxx/test_xxx.py -v

# 5. 提交代码
git add .
git commit -m "feat: add xxx module automation"
git push origin feature/xxx
```

---

## 🛠️ 常用命令

```bash
# 运行测试
scripts\run_tests.bat                    # 运行所有测试
scripts\run_tests.bat modules/me/        # 运行单个模块
scripts\run_tests.bat -m smoke           # 运行冒烟测试
scripts\run_tests.bat -m p0 -r           # 运行 P0 用例并生成报告

# 生成报告
scripts\generate_report.bat

# 调试
pytest modules/me/test_me.py::TestMePageEntry::test_001_click_me_tab -v
pytest -x                                # 遇到错误停止
pytest --tb=long                         # 详细错误信息
```

---

## 📚 文档导航

| 文档 | 内容 |
|------|------|
| [TEAM_ONBOARDING.md](TEAM_ONBOARDING.md) | 团队接入总指南 |
| [ROADMAP.md](ROADMAP.md) | 分模块实施路线图 |
| [docs/01-环境搭建.md](docs/01-环境搭建.md) | 详细环境搭建步骤 |
| [docs/02-快速开始.md](docs/02-快速开始.md) | 5 分钟快速上手 |
| [docs/03-编写用例规范.md](docs/03-编写用例规范.md) | 代码规范 |
| [docs/04-常见问题.md](docs/04-常见问题.md) | FAQ |

---

## 📊 项目状态

| 模块 | 状态 | 用例数 |
|------|------|--------|
| 个人中心 (Me) | ✅ 已完成 | 12 |
| 登录/注册 | 🟡 进行中 | - |
| 首页/设备 | ⬜ 待开始 | - |
| 消息/云服务 | ⬜ 待开始 | - |
| 设置/系统 | ⬜ 待开始 | - |

---

## 💡 关键特性

- ✅ **一键环境搭建** - `setup.bat` 自动完成环境配置
- ✅ **模块化开发** - 各模块独立，便于并行开发
- ✅ **丰富的报告** - Allure 报告 + 失败自动截图
- ✅ **代码模板** - 复制即用，统一规范
- ✅ **详细文档** - 从环境搭建到常见问题全覆盖

---

## 🤝 协作规范

1. **不要修改 `framework/` 目录** - 框架核心代码
2. **在 `modules/` 目录开发** - 你的模块代码
3. **遵循编码规范** - 参考 `docs/03-编写用例规范.md`
4. **及时提交代码** - 每天 push 到远程分支

---

## 📞 支持

遇到问题？
1. 查看 [docs/04-常见问题.md](docs/04-常见问题.md)
2. 在群里询问
3. 联系框架负责人

---

*框架版本: v1.0*  
*最后更新: 2026-03-30*
