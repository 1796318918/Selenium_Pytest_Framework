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
            # self.driver.implicitly_wait(10)
            log.info("打开网页：%s" % url)
        except TimeoutException:
            raise TimeoutException("打开%s超时，请检查网络或网址服务器！" % url)

    # staticmethod 是指静态方法，不同于 类方法和实例方法
    # 静态方法不用 self 作为第一个参数，且不能访问类属性和实例属性
    # 把这种方法写在类中仅仅只是为了便于管理,和强调它在逻辑上和页面操作紧密相关
    # 应用静态方法时，不需要初始化实例。而是直接使用 WebPage.element_locator()
    @staticmethod
    def element_locator(func, locator):
        """元素定位器"""
        name, value = locator
        return func(cm.LOCAL_MODE[name], value)

    def find_element(self, locator):
        """查找单个元素"""
        # lambda *args: self.wait.until(EC.presence_of_element_located(args)) 中
        # *args 会接收多个参数并用元组组装起来，调用 element_locator 后 args 就是 (cm.LOCAL_MODE[name], value) 这个元组
        # 函数变成 self.wait.until(EC.presence_of_element_located((cm.LOCAL_MODE[name], value)))
        return WebPage.element_locator(lambda *args: self.wait.until(
            EC.presence_of_element_located(args)), locator)

    def find_elements(self, locator):
        """查找多个相同的元素"""
        return WebPage.element_locator(lambda *args: self.wait.until(
            EC.presence_of_all_elements_located(args)), locator)

    def elements_num(self, locator):
        """相同元素的个数"""
        number = len(self.find_elements(locator))
        log.info("相同元素：{}".format(locator, number))
        return number

    def input_text(self, locator, txt):
        """输入，先清空"""
        # sleep(0.5)
        # ele = self.find_element(locator)
        ele = self.element_locator(lambda *args: self.wait.until(
            EC.element_to_be_clickable(args)), locator)
        ele.clear()
        ele.send_keys(txt)
        log.info("输入文本：{}".format(txt))

    def is_click(self, locator):
        """点击"""
        self.find_element(locator).click()
        sleep()
        log.info("点击元素：{}".format(locator))

    def element_text(self, locator):
        """获取当前元素的文本"""
        _text = self.find_element(locator).text
        log.info("获取文本：{}".format(_text))
        return _text

    @property
    def get_source(self):
        """获取页面源码"""
        return self.driver.page_source

    def refresh(self):
        """F5 刷新"""
        self.driver.refresh()
        # self.driver.implicitly_wait(30)