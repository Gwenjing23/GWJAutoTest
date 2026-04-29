@echo off
chcp 65001 >nul
echo ==========================================
echo  牵心 Pro 自动化测试 - 报告生成脚本
echo ==========================================
echo.

cd /d "%~dp0.."

:: 检查是否有测试结果
if not exist "reports\allure-results" (
    echo [错误] 没有找到测试结果数据
    echo 请先运行测试: pytest --alluredir=./reports/allure-results
    pause
    exit /b 1
)

echo [1/2] 生成 Allure 报告...
allure generate ./reports/allure-results -o ./reports/allure-report --clean
if errorlevel 1 (
    echo [错误] 报告生成失败，请检查 Allure 是否安装
    echo 安装命令: npm install -g allure-commandline
    pause
    exit /b 1
)
echo [OK] 报告已生成: reports/allure-report/

echo.
echo [2/2] 启动报告服务...
echo 报告将在浏览器中打开...
echo.
allure open ./reports/allure-report
