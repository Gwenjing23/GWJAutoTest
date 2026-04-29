"""
手动完成注册登录，保持APP在已登录状态
然后运行个人中心测试
"""
import time
import random
import string
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

def main():
    # 创建driver
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.automation_name = 'UiAutomator2'
    options.device_name = '45141JEKB06370'
    options.udid = '45141JEKB06370'
    options.platform_version = '16'
    options.app_package = 'com.huiyun.care.viewerpro'
    options.app_activity = 'com.huiyun.care.viewer.ad.AdvertisingActivity'
    options.no_reset = False
    options.auto_grant_permissions = True

    print("正在启动APP...")
    driver = webdriver.Remote('http://localhost:4723', options=options)
    driver.implicitly_wait(10)
    
    time.sleep(3)
    print("APP启动完成")
    
    # 处理隐私弹窗
    print("处理隐私弹窗...")
    for i in range(5):
        try:
            agree_btn = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/agree_tv')
            if agree_btn.is_displayed():
                agree_btn.click()
                print("点击同意并继续")
                time.sleep(3)
                break
        except:
            time.sleep(1)
    
    # 生成随机邮箱
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    email = f'auto{random_str}@163.com'
    print(f"使用邮箱: {email}")
    
    # 等待登录页面
    time.sleep(2)
    
    # 输入邮箱
    print("输入邮箱...")
    account_input = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/account_et')
    account_input.clear()
    account_input.send_keys(email)
    time.sleep(1)
    
    # 勾选协议
    print("勾选协议...")
    agreement_cb = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/agreement_cb')
    agreement_cb.click()
    time.sleep(1)
    
    # 点击继续
    print("点击继续...")
    continue_btn = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/continue_but')
    continue_btn.click()
    time.sleep(3)
    
    # 输入验证码
    print("输入验证码...")
    try:
        verify_input = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/verify_code_et')
        verify_input.send_keys('1234')
        time.sleep(1)
        
        # 点击登录
        login_btn = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/login_but')
        login_btn.click()
        print("点击登录")
        time.sleep(5)
    except Exception as e:
        print(f"验证码页面异常: {e}")
        # 可能是密码页面
        try:
            password_input = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/password_et')
            password_input.send_keys('Test1234')
            time.sleep(1)
            login_btn = driver.find_element(AppiumBy.ID, 'com.huiyun.care.viewerpro:id/login_but')
            login_btn.click()
            print("使用密码登录")
            time.sleep(5)
        except Exception as e2:
            print(f"密码页面也异常: {e2}")
    
    # 检查是否登录成功（进入首页）
    time.sleep(3)
    page_source = driver.page_source
    if "device" in page_source or "首页" in page_source or "设备" in page_source:
        print("登录成功，已进入首页")
    else:
        print("可能还在登录流程中")
    
    print("注册登录流程完成，保持APP运行")
    print(f"账号: {email}")
    
    # 保持driver运行，不quit
    input("按回车键结束并关闭driver...")
    driver.quit()

if __name__ == "__main__":
    main()
