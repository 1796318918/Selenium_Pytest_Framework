import os
import yaml
from config.conf import cm


class Element(object):
    """获取元素"""

    def __init__(self, name):
        self.file_name = "%s.yaml" % name
        self.element_path = os.path.join(cm.ELEMENT_PATH, self.file_name)

        if not os.path.exists(self.element_path):
            raise FileNotFoundError("%s 文件不存在" % self.element_path)
        with open(self.element_path, encoding="utf-8") as f:
            # 解析后的内容会变成一个 Python 字典，并存入实例变量 self.data 中
            self.data = yaml.safe_load(f)

    # 让实例对象能够像字典一样括号取指，如 search["搜索框"]，得到 "id==kw"
    def __getitem__(self, item):
        """获取属性"""
        data = self.data.get(item)
        if data:
            name, value = data.split("==")
            return name, value
        raise ArithmeticError("{} 中不存在关键字：{}".format(self.file_name, item))


if __name__ == "__main__":
    search = Element("search")
    print(search["搜索框"])
