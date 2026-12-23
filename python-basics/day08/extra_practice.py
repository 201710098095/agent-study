"""
Day 8 加练：生成器、装饰器、上下文管理器（共 8 题）

运行方式（在 python-basics 目录下）：
    uv run day08/extra_practice.py

把每个 TODO 补全，再运行查看 [OK] / [X]。
卡住就看每题下面的「提示」，或者翻 advanced_demo.py 对应段落。
"""

import io
import time
from contextlib import contextmanager, redirect_stdout
from functools import wraps


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 题 1（热身）：生成器表达式 ══════════════
print("── 题 1：生成器表达式 ──")

# TODO 1：用生成器表达式创建 squares_gen，产出 n * n，n 取 range(5)
# 提示：列表推导式是 [n * n for n in range(5)]，生成器表达式把 [] 换成 ()
squares_gen = None

check(
    "1.1 产出 0,1,4,9,16",
    list(squares_gen) if squares_gen is not None else None,
    [0, 1, 4, 9, 16],
)
check("1.2 是生成器（惰性对象）", hasattr(squares_gen, "__next__"), True)


# ══════════════ 题 2（热身）：倒数生成器 ══════════════
print("── 题 2：倒数生成器 ──")


def countdown(n):
    """从 n 倒数到 1，逐个 yield（n=0 时不产出任何东西）"""
    # TODO 2：实现倒数生成器
    yield from ()


check("2.1 从 5 倒数", list(countdown(5)), [5, 4, 3, 2, 1])
check("2.2 边界 n=1", list(countdown(1)), [1])
check("2.3 n=0 无输出", list(countdown(0)), [])


# ══════════════ 题 3（基础）：过滤偶数 ══════════════
print("── 题 3：过滤偶数 ──")


def even_numbers(nums):
    """从 nums 中过滤出偶数逐个 yield（提示：if x % 2 == 0: yield x）"""
    # TODO 3：实现过滤生成器
    yield from ()


check("3.1 过滤偶数", list(even_numbers([1, 2, 3, 4, 5, 6])), [2, 4, 6])
check("3.2 全是奇数", list(even_numbers([1, 3, 5])), [])
check("3.3 包含 0", list(even_numbers([0, 3])), [0])


# ══════════════ 题 4（基础）：累计和生成器 ══════════════
print("── 题 4：累计和 ──")


def running_total(nums):
    """
    依次产出「累计和」：例如 [1, 2, 3, 4] → 产出 1, 3, 6, 10
    提示：total = 0；for x in nums: total += x; yield total
    """
    # TODO 4：实现累计和生成器
    yield from ()


check("4.1 累计和", list(running_total([1, 2, 3, 4])), [1, 3, 6, 10])
check("4.2 空列表", list(running_total([])), [])


# ══════════════ 题 5（中等）：日志装饰器 ══════════════
print("── 题 5：日志装饰器 ──")


def log_call(func):
    """
    装饰器：每次调用被装饰函数时打印 f"调用 {func.__name__}{args}"，然后返回原函数结果
    要求保留原函数名和文档（@wraps 已写好）
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        # TODO 5：先 print(...)，再 return func(*args, **kwargs)
        return func(*args, **kwargs)

    return wrapper


@log_call
def multiply(a, b):
    return a * b


buf = io.StringIO()
with redirect_stdout(buf):
    result = multiply(3, 4)
check("5.1 返回值正确", result, 12)
check("5.2 打印调用信息", "调用 multiply(3, 4)" in buf.getvalue(), True)
check("5.3 保留函数名", multiply.__name__, "multiply")


# ══════════════ 题 6（中等）：带参数的装饰器 ══════════════
print("── 题 6：带参数的装饰器 ──")


def prefix(tag):
    """带参数的装饰器：给被装饰函数的返回值前加上 f"[{tag}] " 前缀；保留原函数名"""

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # TODO 6：拿到 func 的返回值，在前面加上 f"[{tag}] " 再返回
            return func(*args, **kwargs)

        return wrapper

    return decorator


@prefix("INFO")
def greet(name):
    return f"你好，{name}"


check("6.1 加前缀", greet("小明"), "[INFO] 你好，小明")
check("6.2 保留函数名", greet.__name__, "greet")


# ══════════════ 题 7（中等）：类实现上下文管理器 ══════════════
print("── 题 7：上下文管理器类 ──")


class Timer:
    """
    用法：
        with Timer() as t:
            ...耗时操作...
        print(t.elapsed)   # 耗时（秒）
    __enter__ 进入 with 块时调用，__exit__ 退出时调用（即使块里出错也会调用）
    """

    def __enter__(self):
        # TODO 7：记录开始时间 self.start = time.perf_counter()，并 return self
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        # TODO 7：计算 self.elapsed = time.perf_counter() - self.start
        pass


with Timer() as t:
    time.sleep(0.05)
elapsed = getattr(t, "elapsed", None)
check("7.1 记录了耗时（float 且 >= 0.04）", isinstance(elapsed, float) and elapsed >= 0.04, True)
check("7.2 with ... as 拿到的是 Timer 实例", isinstance(t, Timer), True)


# ══════════════ 题 8（挑战）：用 @contextmanager 吞异常 ══════════════
print("── 题 8：@contextmanager 吞异常 ──")


@contextmanager
def suppress_errors():
    """
    上下文管理器：with 块内抛 ValueError 时忽略它，程序继续；其他异常照常抛出
    提示：
        try:
            yield
        except ValueError:
            pass
    """
    # TODO 8：用 try / except ValueError 包住 yield
    yield


try:
    with suppress_errors():
        raise ValueError("boom")
    print("[OK] 8.1 ValueError 被吞掉")
except ValueError:
    print("[X] 8.1 ValueError 应被吞掉：异常抛出来了")

try:
    with suppress_errors():
        raise TypeError("boom")
    print("[X] 8.2 TypeError 不应被吞掉：没有抛异常")
except TypeError:
    print("[OK] 8.2 TypeError 照常抛出")
