"""
Day 4 练习：5 个小工具函数（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day04/tools.py

要求：补全 5 个函数，每个函数都写返回值（return），运行后由 check 自动验证。
全部显示 [OK] 即完成。
"""


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 工具 1：greet —— 默认参数 ══════════════
def greet(name, greeting="你好"):
    """
    返回问候语：greeting + "，" + name
    例：greet("张三")        -> "你好，张三"
        greet("李四", "早上好") -> "早上好，李四"
    提示：用 f-string 拼字符串
    """
    # TODO 1：在这里 return 拼好的问候语
    return f"{greeting}，{name}"


# ══════════════ 工具 2：sum_all —— *args 可变参数 ══════════════
def sum_all(*args):
    """
    返回所有传入数字的总和
    例：sum_all(1, 2, 3) -> 6
        sum_all()       -> 0
    提示：*args 会把传进来的参数打包成元组，可以直接用 sum(args)
    """
    # TODO 2：返回总和
    return sum(args)


# ══════════════ 工具 3：build_profile —— **kwargs 关键字参数 ══════════════
def build_profile(**kwargs):
    """
    把任意关键字参数拼成字符串，格式："key1=value1、key2=value2"
    例：build_profile(name="张三", age=20) -> "name=张三、age=20"
    提示：
      1. 遍历 kwargs.items()，把每项拼成 f"{key}={value}"
      2. 结果放进列表，最后用 "、".join(...) 连接
    """
    parts = []
    # TODO 3：遍历 kwargs.items()，把 f"{key}={value}" 追加到 parts
    for key, value in kwargs.items():
        parts.append(f"{key}={value}")
    return "、".join(parts)


# ══════════════ 工具 4：safe_divide —— 条件 + 返回值 ══════════════
def safe_divide(a, b):
    """
    返回 a / b；如果 b 等于 0，返回 None（避免除零报错）
    例：safe_divide(10, 2) -> 5.0
        safe_divide(10, 0) -> None
    提示：用 if 判断 b == 0 就 return None，否则 return a / b
    """
    # TODO 4：补全除零保护
    if b != 0:
        return a / b
    return None


# ══════════════ 工具 5：stats —— 返回多个值（元组） ══════════════
def stats(numbers):
    """
    输入一个数字列表，返回 (最小值, 最大值, 平均值) 三元组
    例：stats([4, 2, 8]) -> (2, 8, 4.666666666666667)
    提示：
      最小值 min(numbers)，最大值 max(numbers)，
      平均值 sum(numbers) / len(numbers)
      用 return 最小值, 最大值, 平均值 一次返回三个值
    """
    # TODO 5：返回 (最小值, 最大值, 平均值)
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


# ───────────── 验证部分（补全函数后即可运行） ─────────────
print("── 工具 1：greet ──")
check("1.1 默认问候", greet("张三"), "你好，张三")
check("1.2 自定义问候", greet("李四", "早上好"), "早上好，李四")

print("── 工具 2：sum_all ──")
check("2.1 三个数", sum_all(1, 2, 3), 6)
check("2.2 没有参数", sum_all(), 0)

print("── 工具 3：build_profile ──")
check("3.1 两个字段", build_profile(name="张三", age=20), "name=张三、age=20")

print("── 工具 4：safe_divide ──")
check("4.1 正常除法", safe_divide(10, 2), 5.0)
check("4.2 除数为 0", safe_divide(10, 0), None)

print("── 工具 5：stats ──")
result = stats([4, 2, 8])
if isinstance(result, tuple) and len(result) == 3:
    low, high, avg = result              # 解包三元组
    check("5.1 最小值", low, 2)
    check("5.2 最大值", high, 8)
    check("5.3 平均值", round(avg, 2), 4.67)
else:
    print(f"[X] 5.1 最小值：期望 2，实际 {result!r}")
    print("[X] 5.2 最大值：期望 8（stats 尚未返回三元组）")
    print("[X] 5.3 平均值：期望 4.67（stats 尚未返回三元组）")
