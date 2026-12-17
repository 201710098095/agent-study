"""
Day 5 演示：import 标准库 / 自定义模块 / 包

运行方式（在 python-basics 目录下）：
    uv run day05/modules_demo.py
"""

# ───────────── 1. 导入标准库（Python 自带，无需安装） ─────────────
import math                    # 整体导入：用的时候写 math.xxx
from random import randint     # 导入指定名字：直接用 randint
import datetime as dt          # 起别名：用的时候写 dt.xxx

print(math.sqrt(16))                  # 4.0
print(math.floor(3.9))                # 3（向下取整）
print(randint(1, 6))                  # 1~6 随机整数（每次运行可能不同）
print(dt.date(2026, 12, 17))          # 2026-12-17
print(dt.date(2026, 12, 17).weekday())  # 3（周一=0，所以周四=3）

# ───────────── 2. 导入自定义模块（同目录下的 my_tools.py） ─────────────
import my_tools                 # 模块名 = 文件名去掉 .py
from my_tools import shout      # 也可以只导入其中一个函数

print(my_tools.MODULE_NAME)     # my_tools
print(my_tools.double(3))       # 6
print(shout("hello"))           # HELLO!
# 注意：import my_tools 时，my_tools.py 里的 if __name__ == "__main__": 块不会执行；
#       直接运行 my_tools.py 时才会执行（可以对比运行 uv run day05/my_tools.py 的输出）

# ───────────── 3. 导入包里的模块（gradebook 是目录 + __init__.py） ─────────────
from gradebook import stats     # 从 gradebook 包导入 stats 模块
from gradebook.stats import top_student  # 也可以直接导入包里的某个函数

print(stats.ranking({"a": 1, "b": 2}))   # [('b', 2), ('a', 1)]
print(top_student({"a": 1, "b": 2}))     # ('b', 2)

# ───────────── 4. __name__：当前模块的名字 ─────────────
print(__name__)                 # 直接运行本文件 → __main__
