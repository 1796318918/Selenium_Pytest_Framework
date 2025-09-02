"""
因为我们很多的模块会用到时间戳，或者日期等等字符串，所以我们先单独把时间封装成一个模块
然后让其他模块来调用即可
"""
import time
import datetime
from functools import wraps


def timestamp():
    """时间戳"""
    return time.time()


def dt_strftime(fmt="%Y%m"):
    """datetime 格式化时间"""
    return datetime.datetime.now().strftime(fmt)


def sleep(seconds=1.0):
    """睡眠时间"""
    time.sleep(seconds)


def running_time(func):
    """函数运行时间"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = timestamp()
        res = func(*args, **kwargs)
        print(f"校验元素done！用时%.3f秒！"%(timestamp() - start))
        return res

    # 返回装饰器包装好的 func 原始函数
    # 相当于把一个函数 func 包装了起来，保留了它原本的功能，并在此基础上添加了计时的功能。然后返回包装好的新函数
    return wrapper


if __name__ == "__main__":
    print(dt_strftime("%Y%m%d %H%M%S"))