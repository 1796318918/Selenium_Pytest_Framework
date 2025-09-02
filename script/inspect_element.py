"""
对 search.yaml 进行简单的审查
"""
import os
import yaml
from config.conf import cm
from utils.times import running_time


# 语法糖 调用 inspect_element() 实际上是
# inspect_element = running_time(inspect_element())
# running_time 中的 wrapper 函数来执行 inspect_element
@running_time
def inspect_element():
    """
    检查所有元素是否正确
    只做简单的检查
    """

    for files in os.listdir(cm.ELEMENT_PATH):
        _path = os.path.join(cm.ELEMENT_PATH, files)
        with open(_path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        for k in data.values():
            try:
                pattern, value = k.split("==")
            except ValueError:
                raise Exception("元素表达式中没有 '=='")
            if pattern not in cm.LOCAL_MODE:
                raise Exception("%s中元素【%s】没有指定类型" % (_path, k))
            elif pattern == "xpath":
                assert "//" in value,\
                "%s中元素【%s】XPath类型与值不匹配" % (_path, k)
            elif pattern == "css":
                assert "//" not in value,\
                "%s中元素【%s】css类型与值不匹配" % (_path, k)
            else:
                assert value, '%s中元素【%s】类型与值不匹配' % (_path, k)

if __name__ == "__main__":
    inspect_element()