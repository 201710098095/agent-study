"""
Day 8 练习：计时装饰器 + 分页生成器（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day08/practice.py          # 运行 demo，查看效果
    uv run day08/practice.py --check  # 自动检查，补全后应全部 [OK]

任务：补全 6 个 TODO（3 个生成器 + 2 个装饰器 + 1 个上下文管理器）。
补全前运行不会崩溃，但生成器不会产出内容、装饰器不会打印计时。
"""

import io
import sys
import time
from contextlib import contextmanager, redirect_stdout
from functools import wraps
from itertools import count


# ══════════════ TODO 1：分页生成器 ══════════════
def paginate(items, page_size):
    """
    把列表 items 按 page_size 条一页分页，每次 yield 一页（list）
    例：list(paginate([1, 2, 3, 4, 5], 2)) → [[1, 2], [3, 4], [5]]
    要求：page_size <= 0 时 raise ValueError("page_size 必须是正整数")
    提示：
      - 校验写在 yield 之前（注意：生成器函数体在第一次 next 时才执行）
      - for i in range(0, len(items), page_size): yield items[i:i + page_size]
    """
    # TODO 1：实现分页生成器
    if page_size <= 0:
        raise ValueError("page_size 必须是正整数")
    for i in range(0, len(items), page_size):
        yield items[i:i + page_size]
    yield from ()          # 占位：什么都不产出


# ══════════════ TODO 2：展平嵌套列表 ══════════════
def flatten(nested):
    """
    把嵌套列表展平成一维，逐个 yield 元素
    例：list(flatten([[1, 2], [3], [4, 5, 6]])) → [1, 2, 3, 4, 5, 6]
    提示：for sub in nested: yield from sub（yield from 会把子列表里的元素逐个产出）
    """
    # TODO 2：实现展平生成器
    for sub in nested:
        yield from sub


# ══════════════ TODO 3：取前 n 个 ══════════════
def take(iterable, n):
    """
    从任意可迭代对象 iterable 中取前 n 个元素逐个 yield（惰性：不把整个 iterable 转成列表）
    例：list(take(count(0), 5)) → [0, 1, 2, 3, 4]   （count(0) 是无限序列，不会死循环）
    提示：
      for i, item in enumerate(iterable):
          if i >= n: break
          yield item
    """
    # TODO 3：实现 take 生成器
    for i, item in enumerate(iterable):
        if i >= n:
            break
        yield item
    yield from ()


# ══════════════ TODO 4：计时装饰器 ══════════════
def timer(func):
    """
    装饰器：调用被装饰函数时，打印一行计时信息，并返回原函数的结果
    打印格式：[timer] {函数名} 耗时 {耗时:.4f}s
    要求：
      - 用 time.perf_counter() 计时
      - 支持任意参数（*args / **kwargs，已写好）
      - 保留原函数名（@wraps(func) 已经写好了，不要删）
      - return 原函数返回值
    例：
      @timer
      def add(a, b): return a + b
      add(1, 2)   # 打印 [timer] add 耗时 0.0000s，返回 3
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        # TODO 4：记录开始时间 → 调用 func → 计算耗时并打印 → 返回结果
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"[timer] {func.__name__} 耗时 {end_time - start_time:.4f}s")
        return result
    return wrapper


# ══════════════ TODO 5：带参数的装饰器 ══════════════
def repeat(times):
    """
    带参数的装饰器：让被装饰函数被调用 times 次，返回最后一次的结果
    例：
      @repeat(3)
      def say_hi(): print("你好")
      say_hi()   # 打印 3 次 "你好"
    提示：三层结构：
      def repeat(times):          ← 外层接收装饰器参数
          def decorator(func):    ← 中层接收被装饰函数
              @wraps(func)
              def wrapper(*args, **kwargs):
                  ...             ← 内层是真正替换原函数的逻辑
              return wrapper
          return decorator
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # TODO 5：循环调用 func times 次，返回最后一次的结果
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


# ══════════════ TODO 6：上下文管理器计时 ══════════════
@contextmanager
def timer_block(label):
    """
    with timer_block("说明") 进入时开始计时，退出时打印：
        [timer] {label} 耗时 {耗时:.4f}s
    要求：用 @contextmanager + yield 实现；用 try / finally 保证块里出错也能打印耗时
    用法：
        with timer_block("计算 1..1000000"):
            sum(range(1_000_000))
    """
    # TODO 6：yield 前记开始时间，yield 后在 finally 里计算并打印耗时
    start_time = time.perf_counter()
    try:
        yield
    finally:
        end_time = time.perf_counter()
        print(f"[timer] {label} 耗时 {end_time - start_time:.4f}s")


# ───────────── demo & 自动检查（已写好，不用改） ─────────────
def run_demo():
    print("── 分页 ──")
    students = [f"学生{i:02d}" for i in range(1, 24)]   # 23 个学生
    for i, page in enumerate(paginate(students, 10), start=1):
        print(f"第 {i} 页（{len(page)} 人）：{page}")

    print("── 展平 ──")
    print(list(flatten([[1, 2], [3], [4, 5, 6]])))

    print("── 取前 5 个（无限序列 count）──")
    print(list(take(count(0), 5)))

    print("── 计时装饰器 ──")

    @timer
    def slow_sum(n):
        time.sleep(0.2)          # 模拟耗时操作
        return sum(range(n + 1))

    print("结果：", slow_sum(100))

    print("── 带参数装饰器 repeat ──")

    @repeat(3)
    def say_hello():
        print("你好")

    say_hello()

    print("── 上下文管理器计时 ──")
    with timer_block("计算 1..1000000"):
        total = sum(range(1_000_000))
    print("结果：", total)


def check(label, actual, expected):
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


def run_check():
    # TODO 1
    check("1.1 基本分页", [list(p) for p in paginate([1, 2, 3, 4, 5], 2)], [[1, 2], [3, 4], [5]])
    check("1.2 正好整除", [list(p) for p in paginate([1, 2, 3, 4], 2)], [[1, 2], [3, 4]])
    check("1.3 空列表", list(paginate([], 3)), [])
    check("1.4 返回生成器", hasattr(paginate([1, 2], 1), "__next__"), True)
    try:
        list(paginate([1, 2, 3], 0))
        print("[X] 1.5 page_size=0 应抛 ValueError：没有抛异常")
    except ValueError:
        print("[OK] 1.5 page_size=0 抛 ValueError")

    # TODO 2
    check("2.1 展平嵌套列表", list(flatten([[1, 2], [3], [4, 5, 6]])), [1, 2, 3, 4, 5, 6])
    check("2.2 空子列表", list(flatten([[], [], []])), [])

    # TODO 3
    check("3.1 无限序列取 5 个", list(take(count(0), 5)), [0, 1, 2, 3, 4])
    check("3.2 数量不足时取全部", list(take([1, 2], 5)), [1, 2])
    check("3.3 take 返回生成器", hasattr(take([1], 1), "__next__"), True)

    # TODO 4
    @timer
    def add(a, b):
        """两数相加"""
        return a + b

    check("4.1 返回值透传", add(2, 3), 5)
    check("4.2 保留函数名", add.__name__, "add")
    check("4.3 保留文档字符串", add.__doc__, "两数相加")

    buf = io.StringIO()

    @timer
    def tiny():
        time.sleep(0.05)

    with redirect_stdout(buf):
        tiny()
    check("4.4 打印计时信息", "[timer] tiny 耗时" in buf.getvalue(), True)

    # TODO 5
    calls = []

    @repeat(3)
    def record(x):
        calls.append(x)
        return len(calls)

    result = record("a")
    check("5.1 调用 3 次", len(calls), 3)
    check("5.2 返回最后一次结果", result, 3)
    check("5.3 保留函数名", record.__name__, "record")

    # TODO 6
    buf = io.StringIO()
    with redirect_stdout(buf):
        with timer_block("测试块"):
            time.sleep(0.05)
    check("6.1 打印标签和耗时", "[timer] 测试块 耗时" in buf.getvalue(), True)

    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            with timer_block("异常块"):
                raise RuntimeError("boom")
    except RuntimeError:
        pass
    check("6.2 块内出错也打印耗时", "[timer] 异常块 耗时" in buf.getvalue(), True)


if __name__ == "__main__":
    if "--check" in sys.argv:
        run_check()
    else:
        run_demo()
