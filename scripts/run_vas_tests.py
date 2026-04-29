"""
一键运行全部增值服务测试用例并生成 Allure 报告

用法：
  python scripts/run_vas_tests.py           # 运行全部并生成报告
  python scripts/run_vas_tests.py --no-open # 运行全部但不自动打开报告
  python scripts/run_vas_tests.py --collect # 仅收集用例不运行
"""
import subprocess
import sys
import os

# 增值服务测试文件列表（按执行顺序）
VAS_TEST_FILES = [
    "tests/test_vas_entry.py",
    "tests/test_vas_cloud_storage.py",
    "tests/test_vas_traffic.py",
    "tests/test_vas_sms_alarm.py",
    "tests/test_vas_smart_service.py",
    "tests/test_vas_offline_monitor.py",
    "tests/test_vas_remove_ads.py",
    "tests/test_vas_lifetime_cloud.py",
]

ALLURE_RESULTS = "./reports/allure-results-vas"
ALLURE_REPORT = "./reports/allure-report-vas"


def main():
    no_open = "--no-open" in sys.argv
    collect_only = "--collect" in sys.argv

    # 清理旧报告
    if os.path.exists(ALLURE_RESULTS):
        import shutil
        shutil.rmtree(ALLURE_RESULTS)
    os.makedirs(ALLURE_RESULTS, exist_ok=True)

    # 构建 pytest 命令
    cmd = ["python", "-m", "pytest"] + VAS_TEST_FILES + [
        "-v",
        f"--alluredir={ALLURE_RESULTS}",
    ]
    if collect_only:
        cmd.append("--collect-only")

    print(f"运行命令: {' '.join(cmd)}")
    print("=" * 60)
    result = subprocess.run(cmd)

    if not collect_only:
        # 生成 Allure 报告
        print("\n生成 Allure 报告...")
        subprocess.run(
            f"allure generate {ALLURE_RESULTS} -o {ALLURE_REPORT} --clean",
            shell=True
        )

        if not no_open:
            print("打开 Allure 报告...")
            subprocess.run(f"allure open {ALLURE_REPORT}", shell=True)

    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
