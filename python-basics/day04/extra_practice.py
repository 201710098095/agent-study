"""
Day 4 加练：函数、lambda 与作用域（由易到难，共 8 题）

运行方式（在 python-basics 目录下）：
    uv run day04/extra_practice.py

把每个 TODO 里的 None 换成你的代码，再运行查看 [OK] / [X]。
卡住就看每题下面的「提示」，或者翻 functions_demo.py 对应段落。
"""


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 题 1（热身）：最简单函数 ══════════════
print("── 题 1：定义函数 ──")

# TODO 1：定义函数 double(n)，返回 n 的两倍
def double(n):
    return 2 * n

check("1.1 两倍", double(7), 14)


# ══════════════ 题 2（热身）：默认参数 ══════════════
print("── 题 2：默认参数 ──")

# TODO 2：定义函数 power(base, exp=2)，返回 base ** exp（exp 默认为 2）
def power(base, exp=2):
    return base ** exp

check("2.1 默认平方", power(3), 9)
check("2.2 指定指数", power(2, 5), 32)


# ══════════════ 题 3（热身）：多个返回值 ══════════════
print("── 题 3：返回多个值 ──")

# TODO 3：定义函数 first_and_last(items)，返回 (第一个元素, 最后一个元素)
def first_and_last(items):
    return items[0], items[len(items) - 1]

result = first_and_last([10, 20, 30])
if isinstance(result, tuple) and len(result) == 2:
    first, last = result                 # 解包
    check("3.1 第一个", first, 10)
    check("3.2 最后一个", last, 30)
else:
    check("3.1 第一个", result, 10)
    check("3.2 最后一个", result, 30)


# ══════════════ 题 4（基础）：*args ══════════════
print("── 题 4：*args ──")

# TODO 4：定义函数 multiply_all(*args)，返回所有参数的乘积
# 提示：先写 result = 1，再 for n in args: result = result * n，最后 return result
def multiply_all(*args):
    result = 1
    for n in args:
        result = result * n
    return result

check("4.1 三个数乘积", multiply_all(2, 3, 4), 24)


# ══════════════ 题 5（基础）：**kwargs ══════════════
print("── 题 5：**kwargs ──")

# TODO 5：定义函数 count_fields(**kwargs)，返回关键字参数的个数
# 提示：len(kwargs) 就是字典的键值对数量
def count_fields(**kwargs):
    return len(kwargs)

check("5.1 字段个数", count_fields(name="张三", age=20), 2)


# ══════════════ 题 6（基础）：lambda ══════════════
print("── 题 6：lambda ──")

# TODO 6：用 lambda 定义 triple，返回 n * 3
triple = lambda n: n * 3

if callable(triple):
    check("6.1 三倍", triple(5), 15)
else:
    check("6.1 三倍", triple, 15)


# ══════════════ 题 7（中等）：lambda 作为 key ══════════════
print("── 题 7：排序 key ──")
words = ["banana", "kiwi", "strawberry", "apple"]

# TODO 7：按单词长度从短到长排序
q7 = sorted(words, key=lambda item: len(item))

check("7.1 按长度排序", q7, ["kiwi", "apple", "banana", "strawberry"])

# TODO 8：用 max + key=lambda 找出最长的单词
q8 = max(words, key=lambda item: len(item))

check("8.1 最长单词", q8, "strawberry")
