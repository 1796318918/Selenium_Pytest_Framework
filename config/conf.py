"""
一个文件对整个项目的目录进行管理
不变的常量全部大写，函数全部小写。 符合美观。
"""
import os
from selenium.webdriver.common.by import By
from utils.times import dt_strftime


class ConfigManager(object):
    # 项目目录
    # abspath 是绝对路径，dirname 是当前路径所在的目录，连续两次 dirname 就是往上两层目录即根目录
    # BASE_DIR 这种没有在 __init__ 内定义的属性是 “类属性”，是为所有类的实例共享的。
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # 页面元素目录
    ELEMENT_PATH = os.path.join(BASE_DIR, "page_element")

    # 报告文件
    REPORT_FILE = os.path.join(BASE_DIR, "report.html")

    # 元素定位器类型
    # 将 css xpath 等映射到 By 方法的定位器，代码简单易读
    LOCAL_MODE = {
        "css": By.CSS_SELECTOR,
        "xpath": By.XPATH,
        "id": By.ID,
        "name": By.NAME,
        "class": By.CLASS_NAME
    }

    # 邮件信息
    EMAIL_INFO = {
        "username": "1796318918@qq.com",
        "password": "azxfewyakctpehgd", # 邮箱授权码
        "smtp_host": "smtp.qq.com",
        "smtp_port": 465
    }

    # 收件人
    ADDRESSEE = [
        "1796318918@qq.com",
    ]

    # 装饰器，把下面的方法变成一个属性，可以直接像访问属性一样访问方法，而不需要加括号
    # ConfigManager.log_file() --> ConfigManager.log_file
    @property
    def log_file(self):
        """日志目录"""
        log_dir = os.path.join(self.BASE_DIR, "logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        return os.path.join(log_dir, f"{dt_strftime()}.log")

    @property
    def ini_file(self):
        """配置文件"""
        ini_file = os.path.join(self.BASE_DIR, "config", "config", "config.ini")
        if not os.path.exists(ini_file):
            raise FileNotFoundError("配置文件 %s 不存在！" % ini_file)
        return ini_file


# 创建一个 ConfigManager 实例
cm = ConfigManager()
if __name__ == "__main__":
    print(cm.BASE_DIR)