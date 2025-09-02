"""
用python内置的configparser模块对config.ini文件进行了读取
"""
import configparser
from config.conf import cm

HOST = "HOST" # 便于维护


class ReadConfig(object):
    """配置文件"""

    def __init__(self):
        self.config = configparser.RawConfigParser()  # RawConfigParser 对象不会对 .ini 文件中的 % 做插值处理
        self.config.read(cm.ini_file, encoding="utf-8")  # read 方法读取到特定的 .ini 文件，采用 utf-8 编码确保中文正确读取

    # _ 开头表明该方法不希望被外界直接调用
    def _get(self, section, option):
        """获取"""
        return self.config.get(section, option)

    def _set(self, section, option, value):
        """更新"""
        self.config.set(section, option, value)  # 在内存中修改或更新 section 和 option 的值为 value
        with open(cm.ini_file, "w") as f:
            self.config.write(f)  # 使用 configparse 的write 方法，将内存中（可能已更新）的配置信息写回配置文件

    @property
    def url(self):
        return self._get(HOST, HOST)


ini = ReadConfig()
if __name__ == "__main__":
    print(ini.url)