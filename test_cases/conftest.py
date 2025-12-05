import sys
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# ================= 1. 路径修复 (解决 ModuleNotFoundError) =================
# 获取当前文件所在目录 (.../test_cases)
current_dir = os.path.dirname(os.path.abspath(__file__))
# 获取项目根目录 (.../WebAutoFramework)
project_root = os.path.dirname(current_dir)
# 将根目录加入 Python 搜索路径
if project_root not in sys.path:
    sys.path.insert(0, project_root)
# =======================================================================

import allure

driver = None


@pytest.fixture(scope="function")
def browser():
    global driver

    # ================= 2. 驱动配置 (解决 NoSuchDriverException) =================
    # 这一步非常关键！它会自动下载适合你 Chrome 版本的驱动
    # 并且返回驱动文件的绝对路径，比如: C:\Users\...\chromedriver.exe
    driver_path = ChromeDriverManager().install()

    # 将下载好的路径封装成 Service 对象
    service = Service(executable_path=driver_path)

    # 启动浏览器时，必须传入 service 参数！
    # 这样 Selenium 就不会自己去 Google 下载了，而是直接用我们准备好的驱动
    driver = webdriver.Chrome(service=service)
    # =======================================================================

    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    yield driver  # 测试开始

    driver.quit()  # 测试结束


# 3. 失败截图钩子 (保持不变)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="失败截图",
                attachment_type=allure.attachment_type.PNG
            )