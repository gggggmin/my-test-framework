import pytest
import allure
from pages.login_page import LoginPage


@allure.feature("登录模块")
class TestLogin:

    @allure.story("正常登录测试")
    def test_login_success(self, browser):
        # 1. 初始化页面对象
        login_page = LoginPage(browser)

        # 2. 调用登录方法
        login_page.login("standard_user", "secret_sauce")

        # 3. 断言：根据跳转后的 URL 判断
        assert "inventory.html" in browser.current_url

    @allure.story("异常登录测试 - 数据驱动")
    @pytest.mark.parametrize("user, pwd, expected_msg", [
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out"),
        ("wrong_user", "wrong_pwd", "Username and password do not match"),
        ("", "secret_sauce", "Username is required")
    ])
    def test_login_fail(self, browser, user, pwd, expected_msg):
        login_page = LoginPage(browser)

        login_page.login(user, pwd)

        # 断言：获取页面上的红色报错文字，看是否包含预期内容
        actual_msg = login_page.get_error_msg()
        assert expected_msg in actual_msg