---
inclusion: manual
---

# 环境检测与安装环境依赖

## 系统要求

| 项目 | 最低要求 |
|------|----------|
| 操作系统 | Windows 10/11、macOS 10.15+、Ubuntu 18.04+ |
| Python | 3.8+（推荐 3.10+） |
| Node.js | 18+ LTS |
| 内存 | 8GB+ |
| 磁盘 | 10GB+ |

## 必装软件清单

### 1. Python（3.8+）

```bash
# 验证
python --version

# Windows 安装：https://www.python.org/downloads/
# 安装时务必勾选 "Add Python to PATH"

# Mac
brew install python@3.10
```

### 2. Node.js（LTS）

```bash
# 验证
node --version
npm --version

# Windows 安装：https://nodejs.org/
# Mac
brew install node
```

### 3. Appium

```bash
# 安装
npm install -g appium

# 安装 Android 驱动
appium driver install uiautomator2

# 验证
appium --version
appium driver list
```

### 4. Android SDK / ADB

```bash
# 验证
adb --version
adb devices

# Windows：安装 Android Studio，配置环境变量
# ANDROID_HOME = C:\Users\<用户名>\AppData\Local\Android\Sdk
# Path 添加 %ANDROID_HOME%\platform-tools

# Mac
brew install --cask android-studio
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

### 5. Allure 命令行（报告生成）

```bash
# 验证
allure --version

# Windows：从 GitHub Releases 下载解压并添加到 PATH
# https://github.com/allure-framework/allure2/releases

# Mac
brew install allure
```

## 一键环境初始化

项目提供了一键脚本，自动完成环境检查和依赖安装：

```bash
# Windows
scripts\setup.bat

# 脚本执行内容：
# [1/6] 检查 Python 版本（需 3.8+）
# [2/6] 创建虚拟环境（venv/）
# [3/6] 激活虚拟环境并安装 pip 依赖
# [4/6] 检查 Appium 安装
# [5/6] 检查 ADB 设备连接
# [6/6] 创建本地配置文件
```

## 环境检查脚本

```bash
# 快速检查所有环境项
scripts\check_env.bat

# 检查项：
# 1. Python 版本
# 2. Appium 版本
# 3. UiAutomator2 驱动
# 4. ADB 连接及设备列表
# 5. Python 项目依赖
```

## Python 依赖安装

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 安装依赖（使用清华镜像加速）
pip install --upgrade pip -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 测试设备配置

### Android 真机调试

1. 开启开发者选项：设置 → 关于手机 → 连续点击"版本号"7 次
2. 开启 USB 调试：设置 → 系统 → 开发者选项 → USB 调试
3. USB 连接电脑，手机上允许调试授权
4. 验证：`adb devices` 应显示设备序列号

### 默认设备配置

项目默认绑定设备（可通过环境变量或 `.env` 文件覆盖）：

| 配置项 | 默认值 | 环境变量 |
|--------|--------|----------|
| 设备 UDID | `45141JEKB06370` | `ANDROID_DEVICE_NAME` |
| 平台版本 | `16` | `ANDROID_PLATFORM_VERSION` |
| APP 包名 | `com.huiyun.care.viewerpro` | `ANDROID_APP_PACKAGE` |
| 启动 Activity | `com.huiyun.care.viewer.ad.AdvertisingActivity` | `ANDROID_APP_ACTIVITY` |
| Appium 地址 | `http://localhost:4723` | `APPIUM_URL` |

### 环境变量配置

复制 `.env.example` 为 `.env`，按需修改：

```bash
cp .env.example .env
# 编辑 .env 文件，填写你的设备信息
```

## 常见环境问题排查

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| `pip install` 速度慢 | 默认 PyPI 源 | 加 `-i https://pypi.tuna.tsinghua.edu.cn/simple` |
| `adb devices` 为空 | 驱动/授权问题 | 安装厂商 USB 驱动，重新授权 |
| Appium 端口 4723 占用 | 上次未正常关闭 | `netstat -ano \| findstr 4723` 后 kill |
| 虚拟环境激活失败 | PowerShell 执行策略 | `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| `appium: command not found` | 未全局安装 | `npm install -g appium` |
| UiAutomator2 未安装 | 缺少驱动 | `appium driver install uiautomator2` |
| ANDROID_HOME 未设置 | 环境变量缺失 | 配置系统环境变量指向 SDK 路径 |

## 验证环境就绪

完成所有安装后，执行以下步骤验证：

```bash
# 终端 1：启动 Appium
appium

# 终端 2：运行示例用例
venv\Scripts\activate
pytest tests/test_me.py::TestMePageEntry::test_001_click_me_tab -v
```

看到 `PASSED` 表示环境搭建成功，可以开始开发。
