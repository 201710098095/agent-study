"""
Day 8 演示：生成器 yield、装饰器、上下文管理器

运行方式（在 python-basics 目录下）：
    uv run day08/advanced_demo.py

说明：涉及计时的输出（耗时 0.xxxx s）每次运行会略有不同，属于正常现象。
"""

import time
from contextlib import contextmanager
from functools import wraps
from itertools import count, islice


# ───────────── 1. 生成器函数：yield ─────────────
# 普通函数：一次算完，把全部结果装进列表返回
def make_squares_list(n: int) -> list[int]:
    result = []
    for i in range(1, n + 1):
        result.append(i * i)
    return result


# 生成器函数：函数体里有 yield。
# 调用它不会立刻执行函数体，而是返回一个「生成器对象」；
# 每次 next() 才运行到下一个 yield，产出一个值并暂停在那里，下次 next() 从暂停处继续
def squares(n: int):
    for i in range(1, n + 1):
        yield i * i            # ≈ JS 的 function* + yield


print(make_squares_list(5))    # [1, 4, 9, 16, 25]

gen = squares(5)
print(type(gen).__name__)      # generator
print(next(gen))               # 1 ← 第一次 next：运行到第一个 yield 暂停
print(next(gen))               # 4 ← 第二次 next：从上次暂停处继续到下一个 yield

# for 循环会自动不停调用 next()，直到生成器结束（结束时的 StopIteration 由 for 自动处理）
for value in squares(3):
    print(value, end=" ")      # 1 4 9
print()


# ───────────── 2. 生成器表达式：惰性求值 ─────────────
# 列表推导式：立刻就全部算完，返回 list（数据全在内存里）
# 生成器表达式：把 [] 换成 ()，返回 generator，用到才算（省内存）
list_comp = [i * 2 for i in range(5)]
gen_exp = (i * 2 for i in range(5))
print(list_comp)               # [0, 2, 4, 6, 8]
print(gen_exp)                 # <generator object ...> ← 还没开始算
print(next(gen_exp), next(gen_exp))   # 0 2 ← 用到才算
print(list(gen_exp))           # [4, 6, 8] ← 剩下的（生成器只能消费一次）


# 无限生成器 + islice：数据可以无限，按需取多少算多少
def natural_numbers():
    """无限生成器：1, 2, 3, ...（永远不结束）"""
    n = 1
    while True:
        yield n
        n += 1


print(list(islice(natural_numbers(), 5)))   # [1, 2, 3, 4, 5]
print(next(islice(count(10), 3, None)))     # 13 ← itertools.count(10) 是 10,11,12,13...，islice 跳过前 3 个取第 4 个


# ───────────── 3. 函数是一等公民：高阶函数（装饰器的前置知识） ─────────────
def shout(text: str) -> str:
    return text.upper() + "!"


def whisper(text: str) -> str:
    return text.lower() + "..."


def apply(func, text):                       # 函数可以作为参数传入
    return func(text)


print(apply(shout, "hello"))                 # HELLO!
print(apply(whisper, "HELLO"))               # hello...


def make_exclaimer(func):                    # 函数可以作为返回值（≈ JS 的高阶函数 / React HOC）
    def wrapped(text):
        return func(text) + " ！！！"
    return wrapped


loud_shout = make_exclaimer(shout)
print(loud_shout("hi"))                      # HI! ！！！
print(loud_shout.__name__)                   # wrapped ← 包了一层后名字丢了（下面用 @wraps 解决）


# ───────────── 4. 装饰器：不修改原函数，给它「套一层」额外功能 ─────────────
def log_call(func):
    @wraps(func)                             # 保留原函数的 __name__ / __doc__；不加的话会变成 wrapper
    def wrapper(*args, **kwargs):            # *args / **kwargs 透传任意参数（Day 4 学过）
        print(f"[log] 调用 {func.__name__}({args}, {kwargs})")
        return func(*args, **kwargs)         # 记得调用原函数并把返回值传出去
    return wrapper


@log_call                                    # 等价于 add = log_call(add)
def add(a: int, b: int) -> int:
    """两数相加"""
    return a + b


print(add(2, 3))                             # 先打印 [log] 调用 add((2, 3), {})，再打印 5
print(add.__name__, add.__doc__)             # add 两数相加 ← @wraps 的功劳


# 带参数的装饰器：再套一层函数来接收「装饰器自己的参数」（三层函数）
def repeat(times: int):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(3)                                   # 等价于 greet = repeat(3)(greet)
def greet(name: str):
    print(f"你好，{name}")


greet("小明")                                 # 你好，小明 ×3


# ───────────── 5. 计时装饰器 ─────────────
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()          # 高精度计时（单位：秒）
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timer] {func.__name__} 耗时 {elapsed:.4f}s")
        return result                        # 别忘了把原函数返回值传出去
    return wrapper


@timer
def slow_sum(n: int) -> int:
    time.sleep(0.2)                          # 模拟耗时操作（真实的网络请求 / 模型调用）
    return sum(range(n + 1))


print(slow_sum(100))                         # 先打印 [timer] slow_sum 耗时 0.20xx s，再打印 5050


# ───────────── 6. 上下文管理器：with 语句背后的协议 ─────────────
# 前几天用的 with open(...) as f 会自动关闭文件，靠的就是上下文管理器。
# 类实现：__enter__ 在进入 with 块时调用，__exit__ 在退出 with 块时调用（即使块里出错也会调用）
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self                          # 返回值会绑定给 with ... as 后面的变量

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"[Timer] 耗时 {self.elapsed:.4f}s")
        # 返回 None / False：异常照常往外抛；返回 True 会把异常吞掉（慎用）


with Timer() as t:
    total = sum(range(1_000_000))
print(type(t).__name__)                      # Timer
print(f"sum = {total}")                      # sum = 499999500000


# ───────────── 7. @contextmanager：用生成器写法实现上下文管理器 ─────────────
@contextmanager
def timer_block(label: str):
    start = time.perf_counter()
    try:
        yield                                # yield 之前的代码 ≈ __enter__；yield 之后的代码 ≈ __exit__
    finally:
        elapsed = time.perf_counter() - start
        print(f"[timer] {label} 耗时 {elapsed:.4f}s")


with timer_block("计算 1..1000000"):
    sum(range(1_000_000))


# 还能用来吞掉指定异常：@contextmanager + try/except
@contextmanager
def suppress_value_error():
    """with 块里抛 ValueError 时忽略它（其他异常照常抛出）"""
    try:
        yield
    except ValueError:
        pass


with suppress_value_error():
    int("abc")                               # 会抛 ValueError，被吞掉，程序继续
print("异常被吞掉，程序继续执行")


# ───────────── 小结 ─────────────
# - 生成器：yield 把函数变成「按需产出」的惰性序列（大文件逐行读、分页、LLM 流式输出的基础）
# - 装饰器：@xxx 是「函数 → 新函数」的高阶函数语法糖（日志、计时、重试、缓存）
# - 上下文管理器：with 块进出时自动执行准备 / 清理逻辑（关文件、释放连接、计时）
