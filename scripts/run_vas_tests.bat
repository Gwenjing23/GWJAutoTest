@echo off
REM 一键运行全部增值服务测试用例并生成 Allure 报告
REM 用法：scripts\run_vas_tests.bat

echo ========================================
echo  增值服务模块自动化测试
echo ========================================

REM 清理旧报告
if exist reports\allure-results-vas rd /s /q reports\allure-results-vas
mkdir reports\allure-results-vas 2>nul

echo.
echo [1/3] 运行全部增值服务测试用例...
python -m pytest tests/test_vas_cloud_storage.py tests/test_vas_traffic.py tests/test_vas_sms_alarm.py tests/test_vas_smart_service.py tests/test_vas_offline_monitor.py tests/test_vas_remove_ads.py tests/test_vas_lifetime_cloud.py tests/test_vas_entry.py -v --alluredir=./reports/allure-results-vas

echo.
echo [2/3] 生成 Allure 报告...
allure generate ./reports/allure-results-vas -o ./reports/allure-report-vas --clean

echo.
echo [3/3] 打开 Allure 报告...
allure open ./reports/allure-report-vas

echo.
echo ========================================
echo  测试完成！
echo ========================================
