@echo off
chcp 65001 >nul
echo ==========================================
echo  牵心 Pro 自动化测试 - 环境初始化脚本
echo ==========================================
echo.

set "PROJECT_DIR=%~dp0.."
cd /d "%PROJECT_DIR%"

echo [1/6] 检查 Python 版本...
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Python 未安装，请先安装 Python 3.8+
    pause
    exit /b 1
)
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)"
if errorlevel 1 (
    echo [错误] Python 版本过低，需要 3.8+
    pause
    exit /b 1
)
echo [OK] Python 版本检查通过

echo.
echo [2/6] 创建虚拟环境...
if not exist "venv" (
    python -m venv venv
    echo [OK] 虚拟环境创建成功
) else (
    echo [OK] 虚拟环境已存在
)

echo.
echo [3/6] 激活虚拟环境并安装依赖...
call venv\Scripts\activate.bat
pip install --upgrade pip -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if errorlevel 1 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)
echo [OK] 依赖安装成功

echo.
echo [4/6] 检查 Appium 安装...
appium --version >nul 2>&1
if errorlevel 1 (
    echo [警告] Appium 未安装，请执行: npm install -g appium
) else (
    echo [OK] Appium 已安装
    appium driver list | findstr uiautomator2 >nul
    if errorlevel 1 (
        echo [警告] UiAutomator2 驱动未安装，请执行: appium driver install uiautomator2
    ) else (
        echo [OK] UiAutomator2 驱动已安装
    )
)

echo.
echo [5/6] 检查 ADB 连接...
adb --version >nul 2>&1
if errorlevel 1 (
    echo [警告] ADB 未安装，请安装 Android SDK
) else (
    echo [OK] ADB 已安装
    adb devices | findstr "device$" >nul
    if errorlevel 1 (
        echo [警告] 未检测到连接的设备，请连接手机并开启 USB 调试
    ) else (
        echo [OK] 检测到已连接的设备
        adb devices
    )
)

echo.
echo [6/6] 创建本地配置文件...
if not exist "config\local_settings.py" (
    echo # 本地配置文件 > config\local_settings.py
    echo # 在此覆盖默认设置 >> config\local_settings.py
    echo DEVICE_UDID = ""  # 填写你的设备序列号 >> config\local_settings.py
    echo [OK] 本地配置文件模板已创建
) else (
    echo [OK] 本地配置文件已存在
)

echo.
echo ==========================================
echo  初始化完成！
echo ==========================================
echo.
echo 下一步：
echo 1. 确保手机已连接并开启 USB 调试
echo 2. 启动 Appium: appium
echo 3. 运行测试: pytest modules/me/test_me.py -v
echo.
pause
