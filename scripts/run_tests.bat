@echo off
chcp 65001 >nul
echo ==========================================
echo  牵心 Pro 自动化测试 - 测试运行脚本
echo ==========================================
echo.

cd /d "%~dp0.."
call venv\Scripts\activate.bat

:: 解析参数
set "TEST_PATH="
set "MARKERS="
set "REPORT=false"

:parse_args
if "%~1"=="" goto :done_parsing
if "%~1"=="-m" (
    set "MARKERS=%~2"
    shift
    shift
    goto :parse_args
)
if "%~1"=="-r" (
    set "REPORT=true"
    shift
    goto :parse_args
)
if "%~1"=="-h" (
    goto :show_help
)
set "TEST_PATH=%~1"
shift
goto :parse_args

:done_parsing

:: 如果没有指定路径，默认运行所有测试
if "%TEST_PATH%"=="" set "TEST_PATH=modules/"

echo 测试路径: %TEST_PATH%
if not "%MARKERS%"=="" echo 标记过滤: %MARKERS%
echo.

:: 构建命令
set "CMD=pytest %TEST_PATH% -v"
if not "%MARKERS%"=="" set "CMD=%CMD% -m %MARKERS%"

:: 运行测试
if "%REPORT%"=="true" (
    echo 正在运行测试并生成报告...
    %CMD% --alluredir=./reports/allure-results
    echo.
    echo 生成 Allure 报告...
    allure generate ./reports/allure-results -o ./reports/allure-report --clean
    echo 报告已生成: ./reports/allure-report/index.html
    allure open ./reports/allure-report
) else (
    echo 正在运行测试...
    %CMD%
)

echo.
pause
exit /b

:show_help
echo 用法: run_tests.bat [选项] [测试路径]
echo.
echo 选项:
echo   -m MARKERS    只运行指定标记的测试 (如: smoke, p0, regression)
echo   -r            生成并打开 Allure 报告
echo   -h            显示帮助
echo.
echo 示例:
echo   run_tests.bat                          运行所有测试
echo   run_tests.bat modules/me/              运行个人中心模块
echo   run_tests.bat -m smoke                 运行冒烟测试
echo   run_tests.bat -m p0 -r                 运行 P0 用例并生成报告
echo   run_tests.bat modules/login/ -m p0     运行登录模块的 P0 用例
echo.
pause
