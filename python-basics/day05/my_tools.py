"""
Day 5 演示用自定义模块：可以被其他文件 import

运行方式（在 python-basics 目录下）：
    uv run day05/my_tools.py        ← 直接运行：会执行下面的 if 块
    （被其他文件 import 时，if 块不会执行）
"""

MODULE_NAME = "my_tools"


def double(n):
    """返回 n 的两倍"""
    return n * 2


def shout(text):
    """转大写并加感叹号"""
    return text.upper() + "!"


# 只有「直接运行本文件」时 __name__ 才等于 "__main__"，才会执行下面代码
if __name__ == "__main__":
    print("正在直接运行 my_tools.py，__name__ =", __name__)
    print(double(3))     # 6
    print(shout("hi"))   # HI!
