"""
用来在自动化测试过程中记录一些操作步骤
"""
import logging
from config.conf import cm


class Log:
    """日志设置"""

    def __init__(self):
        self.logger = logging.getLogger()
        if not self.logger.handlers:  # 确保只有第一次创建 Log 实例才会运行 if 代码段
            # 只有级别高于或等于 DEBUG 的日志信息才会被记录，(DEBUG, INFO, WARNING, ERROR, CRITICAL)
            self.logger.setLevel(level=logging.DEBUG)

            # 创建一个 文件处理器(FileHandler)，把日志信息写入文件中
            fh = logging.FileHandler(cm.log_file, encoding="utf-8")
            fh.setLevel(level=logging.INFO)  # fh 只理会 INFO 及以上的记录

            # 创建一个 FileHandler 把日志信息输出控制台
            ch = logging.StreamHandler()
            ch.setLevel(level=logging.INFO)

            # 定义输出的格式
            formatter = logging.Formatter(self.fmt)
            fh.setFormatter(formatter)
            ch.setFormatter(formatter)

            # 把创建好的 文件处理器 和 控制台处理器 配置到总的 logger 上
            # 以后通过 logger 发送的消息，都会同时给这两个处理器处理
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)

    @property
    def fmt(self):
        return "%(levelname)s\t%(asctime)s\t[%(filename)s:%(lineno)d]\t%(message)s"
        # `%(levelname)s`: 日志级别名称 (例如, 'INFO', 'ERROR')
        # `%(asctime)s`: 日志记录发生的时间
        # `%(filename)s`: 记录日志的代码所在的文件名
        # `%(lineno)d`: 代码所在的行号
        # `%(message)s`: 实际的日志消息内容
        # `\t` 是制表符，用于对齐。


log = Log().logger
if __name__ == "__main__":
    log.info("Hello World!")  # 同时使用 文件处理器 和 控制台处理器
