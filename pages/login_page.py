from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # 1. 页面元素定位（Locators）管理在一起，修改方便
    _username_input = (By.ID, "user-name")
    _password_input = (By.ID, "password")
    _login_button   = (By.ID, "login-button")
    _error_message  = (By.CSS_SELECTOR, "h3[data-test='error']")

    # 2. 页面操作
    def login(self, username, password):
        """执行登录的动作"""
        self.send_keys(self._username_input, username)
        self.send_keys(self._password_input, password)
        self.click(self._login_button)

    def get_error_msg(self):
        """获取登录失败的提示信息"""
        return self.get_text(self._error_message)