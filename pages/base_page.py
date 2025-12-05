from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    """
    基础页面类：封装所有页面通用的操作
    """
    def __init__(self, driver):
        self.driver = driver
        # 设置显式等待超时时间为 10 秒
        self.wait = WebDriverWait(self.driver, 10)

    def find_element(self, locator):
        """
        核心方法：查找元素（带显式等待）
        :param locator: 元组类型，例如 (By.ID, "user-name")
        :return: 找到的元素对象
        """
        try:
            # 等待元素出现在 DOM 中（并不一定可见，存在即可）
            # 如果需要等待可见，可以用 EC.visibility_of_element_located(locator)
            return self.wait.until(EC.presence_of_element_located(locator))
        except Exception as e:
            # 如果找不到，打印具体的定位器，方便调试
            print(f"❌ 元素未找到: {locator}")
            raise e

    def click(self, locator):
        """封装点击操作"""
        element = self.find_element(locator)
        element.click()

    def send_keys(self, locator, text):
        """封装输入操作"""
        element = self.find_element(locator)
        element.clear()  # 输入前最好先清空
        element.send_keys(text)

    def get_text(self, locator):
        """封装获取文本操作"""
        return self.find_element(locator).text