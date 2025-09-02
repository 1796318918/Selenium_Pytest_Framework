"""
Selenium 基类的封装方法
"""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

from config.conf import cm
from utils.times import sleep
from utils.logger import log


class WebPage(object):
    """Selenium 基类"""

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 20
        self.wait = WebDriverWait(self.driver, self.timeout)

    def get_url(self, url):
        """打开网站并验证"""
        self.driver.maximize_window()
        self.driver.set_page_load_timeout(60)
        try:
            self.driver.get(url)
            self.driver.implicitly_wait(10)
            log.info("打开网页：%s" % url)
        except TimeoutException:
            raise TimeoutException("打开%s超时，请检查网络或网址服务器！" % url)

    # staticmethod 是指静态方法，不同于 类方法和实例方法
    # 静态方法不用 self 作为第一个参数，且不能访问类属性和实例属性
    # 把这种方法写在类中仅仅只是为了便于管理,和强调它在逻辑上和页面操作紧密相关
    # 应用静态方法时，不需要初始化实例。而是直接使用 WebPage.element_locator()
    @staticmethod
    def element_locator(func, locator):
        # 元素定位器
        name, value = locator
        return func(cm.LOCAL_MODE[name], value)

    def find_element(self, locator):
        # 单个元素定位
        return WebPage.element_locator(lambda *args: self.wait.until(
            EC.presence_of_element_located(args)), locator)
