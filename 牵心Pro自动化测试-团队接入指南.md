# 牵心 Pro 自动化测试 - 团队接入指南

> 目标：基于 WorkBuddy 协同完成牵心 Pro APP 功能自动化测试

---

## 📋 项目概述

### 已完成内容
- ✅ Appium + Python + pytest 框架搭建
- ✅ 个人中心模块（12 个用例）
- ✅ 登录/注册模块（基础框架）
- ✅ Allure 测试报告
- ✅ CI/CD 流水线配置

### 待完成模块
- ⬜ 首页/设备管理
- ⬜ 消息/通知
- ⬜ 云服务/存储
- ⬜ 设置/系统功能

### 团队规模
- 4 人并行开发
- 每人负责 1-2 个模块
- 预计 4-6 周完成

---

## 🚀 成员接入流程（5 步）

### Step 1: 环境准备（10 分钟）

#### 1.1 安装基础软件

| 软件 | 版本要求 | 下载地址 |
|------|---------|---------|
| Python | 3.8+ | https://www.python.org/downloads/ |
| Node.js | 16+ | https://nodejs.org/ |
| Android Studio | 最新版 | https://developer.android.com/studio |
| Git | 最新版 | https://git-scm.com/ |

#### 1.2 安装 Appium

```bash
# 安装 Appium
npm install -g appium

# 安装 Android 驱动
appium driver install uiautomator2

# 验证
appium --version
appium driver list
```

#### 1.3 配置 Android SDK

```bash
# 配置环境变量（Windows）
ANDROID_HOME = C:\Users\<用户名>\AppData\Local\Android\Sdk
Path 添加: %ANDROID_HOME%\platform-tools

# 验证
adb --version
adb devices
```

---

### Step 2: 获取代码（5 分钟）

#### 2.1 克隆仓库

```bash
# 创建项目目录
mkdir qianxin-projects
cd qianxin-projects

# 克隆代码（替换为实际仓库地址）
git clone https://github.com/你的组织/qianxin-automation.git
cd qianxin-automation
```

#### 2.2 安装依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

### Step 3: 验证环境（5 分钟）

```bash
# 1. 检查设备连接
adb devices

# 2. 启动 Appium（终端 1）
appium

# 3. 运行示例测试（终端 2）
pytest modules/me/test_me.py::TestMePageEntry::test_001_click_me_tab -v
```

看到 `PASSED` = **环境搭建成功！**

---

### Step 4: 领取任务（2 分钟）

#### 任务分配表

| 成员 | 负责模块 | 分支名 | 预估用例数 |
|------|---------|--------|-----------|
| 成员 A | 登录/注册完善 | feature/login | 10-15 |
| 成员 B | 首页/设备管理 | feature/home | 15-20 |
| 成员 C | 消息/通知 | feature/message | 10-15 |
| 成员 D | 云服务/存储 | feature/cloud | 10-15 |

#### 创建个人分支

```bash
# 创建并切换到个人分支
git checkout -b feature/你的模块名

# 例如:
git checkout -b feature/home
```

---

### Step 5: 开始开发（持续）

#### 5.1 复制模板

```bash
# 复制模板到个人模块目录
cp -r modules/template modules/你的模块名

# 例如:
cp -r modules/template modules/home
```

#### 5.2 参考示例

**必看示例代码：**
- `modules/me/me_page.py` - 页面对象模型示例
- `modules/me/test_me.py` - 测试用例编写示例
- `framework/pages/base_page.py` - 基础页面类

#### 5.3 编写用例

**开发顺序：**
1. 先写 Page Object（页面元素和操作）
2. 再写测试用例
3. 本地调试通过
4. 提交代码

#### 5.4 提交代码

```bash
# 添加修改的文件
git add .

# 提交（写清楚提交信息）
git commit -m "feat: 添加首页设备列表测试用例"

# 推送到远程
git push origin feature/你的模块名
```

---

## 📝 开发规范

### 目录结构

```
modules/
├── me/                    # 个人中心（已完成）
│   ├── me_page.py
│   └── test_me.py
├── login/                 # 登录注册（成员 A）
│   ├── login_page.py
│   └── test_login.py
├── home/                  # 首页/设备（成员 B）
│   ├── home_page.py
│   ├── device_page.py
│   └── test_home.py
├── message/               # 消息通知（成员 C）
│   ├── message_page.py
│   └── test_message.py
└── cloud/                 # 云服务（成员 D）
    ├── cloud_page.py
    └── test_cloud.py
```

### 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 页面类 | `XxxPage` | `HomePage`, `DevicePage` |
| 测试类 | `TestXxx` | `TestHomePage`, `TestDevice` |
| 测试方法 | `test_xxx` | `test_click_device_item` |
| 元素定位器 | 大写下划线 | `DEVICE_LIST` |

### 代码规范

```python
# ✅ 好的示例
class HomePage(BasePage):
    """首页"""
    
    # 元素定位
    DEVICE_LIST = (AppiumBy.ID, "com.huiyun.care.viewerpro:id/device_list_rv")
    
    def click_first_device(self):
        """点击第一个设备"""
        devices = self.driver.find_elements(*self.DEVICE_LIST)
        if devices:
            devices[0].click()
        return self

# ❌ 避免
class homepage:  # 类名不规范
    def clickDevice(self):  # 方法名不规范
        time.sleep(5)  # 不要用固定等待
        driver.tap([(100, 200)])  # 不要用坐标点击
```

---

## 🛠️ 常用命令

### 运行测试

```bash
# 运行单个用例
pytest modules/me/test_me.py::TestMePageEntry::test_001_click_me_tab -v

# 运行单个模块
pytest modules/me/ -v

# 运行冒烟测试
pytest -m smoke -v

# 运行 P0 用例
pytest -m p0 -v

# 并行执行（4 进程）
pytest -n 4

# 失败重试
pytest --reruns 2
```

### 生成报告

```bash
# 运行测试并生成报告数据
pytest modules/me/ --alluredir=./reports/allure-results

# 生成 HTML 报告
allure generate ./reports/allure-results -o ./reports/allure-report --clean

# 打开报告
allure open ./reports/allure-report

# 或使用一键脚本
scripts/generate_report.bat
```

### Git 操作

```bash
# 查看状态
git status

# 拉取最新代码
git pull origin main

# 创建分支
git checkout -b feature/xxx

# 提交代码
git add .
git commit -m "描述"
git push origin feature/xxx

# 合并主分支
git merge main
```

---

## 📚 学习资源

### 必读文档

1. `docs/01-环境搭建.md` - 详细环境搭建步骤
2. `docs/02-快速开始.md` - 5 分钟上手
3. `docs/03-编写用例规范.md` - 代码规范
4. `docs/04-常见问题.md` - FAQ

### 参考代码

- `modules/me/` - 最完整的示例
- `modules/template/` - 开发模板
- `framework/pages/base_page.py` - 基础类

### 外部资源

- Appium 文档: http://appium.io/docs/
- pytest 文档: https://docs.pytest.org/
- Allure 文档: https://docs.qameta.io/allure/

---

## 🎯 验收标准

### 单个模块验收

- [ ] 所有 P0 用例通过
- [ ] 代码符合规范
- [ ] 有完整的 Allure 报告
- [ ] 通过代码 Review

### 整体项目验收

- [ ] 所有模块完成
- [ ] 回归测试套件可用
- [ ] CI/CD 流水线稳定
- [ ] 文档完整

---

## 📞 支持渠道

| 问题类型 | 联系方式 |
|---------|---------|
| 环境问题 | 查看 `docs/04-常见问题.md` |
| 框架问题 | @框架负责人 |
| 业务问题 | @对应模块负责人 |
| 紧急问题 | 微信群/飞书群 |

---

## ✅ Checklist（新成员自检）

- [ ] Python 3.8+ 已安装
- [ ] Node.js 已安装
- [ ] Appium 已安装并启动正常
- [ ] Android SDK 配置完成
- [ ] 设备连接正常（adb devices 能看到）
- [ ] 代码已克隆到本地
- [ ] 虚拟环境创建并激活
- [ ] 依赖安装成功
- [ ] 示例测试运行通过
- [ ] 已创建个人开发分支
- [ ] 已复制模板开始开发

**全部勾选 = 可以开始正式开发了！**

---

## 📅 项目时间表

| 周次 | 目标 | 交付物 |
|------|------|--------|
| W1 | 环境搭建 + 登录注册完善 | 登录模块 100% |
| W2 | 首页/设备模块 | 首页模块 100% |
| W3 | 消息/云服务模块 | 消息+云服务模块 |
| W4 | 设置/系统 + 回归套件 | 完整回归套件 |
| W5 | 优化 + 文档 | 项目文档完善 |
| W6 | 验收 + 上线 | 项目交付 |

---

*文档版本: v1.0*  
*更新日期: 2026-03-30*  
*项目负责人: [你的名字]*
