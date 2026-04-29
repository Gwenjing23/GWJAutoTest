@echo off
chcp 65001 >nul
echo ==========================================
echo  环境检查工具
echo ==========================================
echo.

echo [检查项]
echo.

echo 1. Python 版本:
python --version 2>nul
if errorlevel 1 (
    echo    [X] Python 未安装
) else (
    echo    [OK] Python 已安装
)

echo.
echo 2. Appium 版本:
appium --version 2>nul
if errorlevel 1 (
    echo    [X] Appium 未安装
    echo        安装命令: npm install -g appium
) else (
    echo    [OK] Appium 已安装
)

echo.
echo 3. UiAutomator2 驱动:
appium driver list 2>nul | findstr "uiautomator2" | findstr "installed" >nul
if errorlevel 1 (
    echo    [X] UiAutomator2 未安装
    echo        安装命令: appium driver install uiautomator2
) else (
    echo    [OK] UiAutomator2 已安装
)

echo.
echo 4. ADB 连接:
adb --version >nul 2>&1
if errorlevel 1 (
    echo    [X] ADB 未安装
) else (
    echo    [OK] ADB 已安装
    echo.
    echo    已连接设备:
    adb devices | findstr "device$" >nul
    if errorlevel 1 (
        echo        [X] 未检测到设备
    ) else (
        adb devices | findstr "device$"
    )
)

echo.
echo 5. 项目依赖:
cd /d "%~dp0.."
python -c "import appium" 2>nul
if errorlevel 1 (
    echo    [X] Python 依赖未安装
    echo        安装命令: pip install -r requirements.txt
) else (
    echo    [OK] Python 依赖已安装
)

echo.
echo ==========================================
echo  检查完成
echo ==========================================

if errorlevel 1 (
    echo.
    echo 提示: 有 [X] 的项目需要修复
) else (
    echo.
    echo 恭喜！环境已就绪，可以开始测试了
)

echo.
pause
