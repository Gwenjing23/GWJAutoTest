"""
导出当前页面的原生 UI 结构（uiautomator dump）
用于获取原生元素的 resource-id、text、content-desc 等属性

用法：
  python scripts/dump_native_ui.py [输出文件路径]

示例：
  python scripts/dump_native_ui.py                          # 输出到 .cache/dump_native.xml
  python scripts/dump_native_ui.py .cache/dump_home.xml     # 输出到指定路径

前置条件：
  - 设备已通过 USB 连接且 ADB 可识别
  - APP 已在目标页面
"""
import os
import sys
import subprocess

DEVICE_UDID = os.getenv('ANDROID_DEVICE_NAME', '6HJDU20410023436')

output_path = sys.argv[1] if len(sys.argv) > 1 else '.cache/dump_native.xml'

# 确保输出目录存在
os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)

print(f"[1] 导出 UI 结构到设备...")
subprocess.run(
    f"adb -s {DEVICE_UDID} shell uiautomator dump --compressed /sdcard/dump.xml",
    shell=True, capture_output=True, text=True
)

print(f"[2] 拉取到本地: {output_path}")
subprocess.run(
    f"adb -s {DEVICE_UDID} pull /sdcard/dump.xml {output_path}",
    shell=True, capture_output=True, text=True
)

print(f"[3] 完成！文件已保存到 {output_path}")
print(f"    使用 parse_dump.py 解析: python scripts/parse_dump.py {output_path} [关键词...]")
