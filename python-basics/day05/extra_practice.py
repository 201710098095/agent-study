"""
Day 5 加练：import、标准库与自定义模块（共 6 题）

运行方式（在 python-basics 目录下）：
    uv run day05/extra_practice.py

把每个 TODO 里的 None 换成你的代码，再运行查看 [OK] / [X]。
提示都在每题下面；可对照 modules_demo.py 和 my_tools.py。
"""


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 题 1（热身）：整体导入标准库 ══════════════
print("── 题 1：import math ──")

# TODO 1：在文件顶部（或这里）写 import math，然后用 math.floor 求 3.9 向下取整
import math
q1 = math.floor(3.9)

check("1.1 math.floor(3.9)", q1, 3)
# 提示：import math 后写 math.floor(3.9)


# ══════════════ 题 2（热身）：from ... import ... ══════════════
print("── 题 2：from math import sqrt ──")

# TODO 2：用 from math import sqrt 的写法，求 81 的平方根
from math import sqrt
q2 = sqrt(81)

check("2.1 sqrt(81)", q2, 9.0)
# 提示：在文件顶部加一行 from math import sqrt，这里直接调用 sqrt(81)


# ══════════════ 题 3（热身）：导入自定义模块的函数 ══════════════
print("── 题 3：from my_tools import double ──")

# TODO 3：从同目录的 my_tools 模块导入 double，计算 double(21)
from my_tools import double
q3 = double(21)

check("3.1 double(21)", q3, 42)
# 提示：from my_tools import double


# ══════════════ 题 4（基础）：模块别名 ══════════════
print("── 题 4：import my_tools as mt ──")

# TODO 4：用 import my_tools as mt 的写法，调用 mt.shout("hi")
import my_tools as mt
q4 = mt.shout("hi")

check("4.1 shout", q4, "HI!")
# 提示：import my_tools as mt 后写 mt.shout("hi")


# ══════════════ 题 5（基础）：__name__ ══════════════
print("── 题 5：__name__ ──")

# TODO 5：直接运行本文件时，__name__ 的值是什么？
# 提示：运行一下 print(__name__) 看看，把结果字符串填进来
q5 = __name__

check("5.1 __name__ 的值", q5, "__main__")


# ══════════════ 题 6（中等）：导入包里的模块 ══════════════
print("── 题 6：from gradebook.stats import ... ──")

# TODO 6：从 gradebook 包的 stats 模块导入 top_student，计算：
#   top_student({"张三": 85, "李四": 92}) -> ("李四", 92)
from gradebook.stats import top_student
q6 = top_student({"张三": 85, "李四": 92})

check("6.1 最高分学生", q6, ("李四", 92))
# 提示：from gradebook.stats import top_student
# 注意：返回的是元组，比较时 ("李四", 92) 也要是元组
