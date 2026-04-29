# 成员环境搭建指南

> 每人一台电脑，从零开始搭建环境

---

## 🚀 快速搭建（10 分钟）

### 第 1 步：安装基础软件（5 分钟）

#### 1.1 安装 Python

**Windows:**
1. 下载 https://www.python.org/downloads/ (3.10+)
2. 安装时勾选 **"Add Python to PATH"**
3. 验证：`python --version`

**Mac:**
```bash
brew install python@3.10
```

#### 1.2 安装 Node.js

**Windows:**
1. 下载 https://nodejs.org/ (LTS 版本)
2. 默认安装
3. 验证：`node --version`

**Mac:**
```bash
brew install node
```

#### 1.3 安装 Appium

```bash
npm install -g appium
appium driver install uiautomator2
```

#### 1.4 安装 Android SDK（Android 测试必需）

**Windows:**
1. 下载 Android Studio: https://developer.android.com/studio
2. 安装时记住 SDK 路径
3. 配置环境变量：
   - `ANDROID_HOME` = SDK 路径
   - Path 添加 `%ANDROID_HOME%\platform-tools`

**验证：**
```bash
adb --version
adb devices
```

---

### 第 2 步：克隆项目（2 分钟）

```bash
# 创建项目目录
mkdir qianxin-projects
cd qianxin-projects

# 克隆代码（替换为实际仓库地址）
git clone https://github.com/你的用户名/qianxin-automation.git
cd qianxin-automation
```

---

### 第 3 步：安装依赖（2 分钟）

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

### 第 4 步：验证环境（1 分钟）

```bash
# 1. 检查设备连接
adb devices

# 2. 启动 Appium（终端 1）
appium

# 3. 运行测试（终端 2）
pytest modules/me/test_me.py::TestMePageEntry::test_001_click_me_tab -v
```

看到 `PASSED` = **环境搭建成功！**

---

## 📝 开始开发

### 1. 创建个人分支

```bash
git checkout -b feature/你的模块名
# 例如: git checkout -b feature/login
```

### 2. 复制模板

```bash
cp -r modules/template modules/你的模块名
# 例如: cp -r modules/template modules/login
```

### 3. 编写用例

编辑文件：
- `modules/你的模块名/xxx_page.py` - 页面对象
- `modules/你的模块名/test_xxx.py` - 测试用例

### 4. 运行测试

```bash
pytest modules/你的模块名/ -v
```

### 5. 提交代码

```bash
git add .
git commit -m "feat: add xxx module automation"
git push origin feature/你的模块名
```

---

## 🔧 常见问题

### Q1: pip 安装慢

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q2: adb 找不到设备

1. 手机开启 USB 调试
2. 重新插拔 USB
3. 执行：
   ```bash
   adb kill-server
   adb start-server
   adb devices
   ```

### Q3: 虚拟环境激活失败（Windows）

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📚 下一步

1. 阅读 `docs/03-编写用例规范.md`
2. 参考 `modules/me/` 已完成的模块
3. 开始编写你的第一个用例

---

**遇到问题随时询问！**
