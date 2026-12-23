# Day 8：进阶特性

- **日期**：2026-12-21
- **所属阶段**：第 2 周 · Python 基础 II
- **今日目标**：掌握生成器与 `yield`、装饰器（类比高阶函数 / HOC）、上下文管理器
- **验收产出**：写一个计时装饰器 + 分页生成器（`python-basics/day08/practice.py`）

---

## 一、今日文件

```
python-basics/day08/
├── advanced_demo.py     ← 演示代码（看 + 改，运行：uv run day08/advanced_demo.py）
├── practice.py          ← 今日练习（补全 6 个 TODO，运行：uv run day08/practice.py / --check）
└── extra_practice.py    ← 加练 8 题（运行：uv run day08/extra_practice.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day08/advanced_demo.py
uv run day08/practice.py           # 运行 demo 看效果
uv run day08/practice.py --check   # 自动检查，补全后应全部 [OK]
uv run day08/extra_practice.py
```

> 今天所有代码都不联网、不写文件。涉及计时的输出（耗时 0.xxxx s）每次运行会略有不同，属于正常现象。

---

## 二、知识点详解

### 1. 生成器与 `yield`（按需产出，惰性执行）

```python
def squares(n):
    for i in range(1, n + 1):
        yield i * i          # ← 函数体里有 yield，这个函数就变成「生成器函数」

gen = squares(5)             # 调用不会立刻执行函数体，而是返回一个「生成器对象」
print(type(gen).__name__)    # generator
print(next(gen))             # 1  ← 第一次 next：运行到第一个 yield 暂停，产出 1
print(next(gen))             # 4  ← 第二次 next：从暂停处继续，运行到下一个 yield 暂停

for value in squares(3):     # for 循环会自动不停调用 next()，直到结束
    print(value)             # 1 4 9（结束时的 StopIteration 由 for 自动处理）
```

- 普通函数 `return` 一次就结束；生成器函数用 `yield` **产出一次、暂停一次**，下次 `next()` 再从暂停处继续
- 和 JS 几乎一样：Python 的 `yield` ≈ JS 的 `function*` + `yield`
- 生成器**只能消费一次**：`for` 遍历完或 `list(gen)` 之后，再遍历就空了
- `yield from 子可迭代对象`：把子序列里的元素逐个产出（比如展平嵌套列表）
- ⚠️ **生成器函数体在第一次 `next()` 时才执行**——写在 `yield` 前的校验/打印，调用 `paginate(...)` 那一刻不会执行，而是 `list(...)` / `for` 开始取值时才执行

**生成器表达式**（把列表推导式的 `[]` 换成 `()`）：

```python
list_comp = [i * 2 for i in range(5)]     # list：立刻算完，全部占内存
gen_exp = (i * 2 for i in range(5))       # generator：用到才算，省内存
next(gen_exp)                              # 0 ← 用的时候才开始算
```

**无限生成器 + `islice`**：数据可以无限，按需取多少算多少：

```python
from itertools import count, islice

def natural_numbers():
    n = 1
    while True:            # 看起来是死循环，但每次 yield 都会暂停，按需取
        yield n
        n += 1

list(islice(natural_numbers(), 5))   # [1, 2, 3, 4, 5]
```

**为什么 Agent 开发要学生成器**：LLM 流式输出就是一个生成器（每来一个 token `yield` 一次）、分页拉取数据、逐行读大文件、惰性数据管道——都是“按需产出”的场景。

### 2. 函数是一等公民：高阶函数（装饰器的前置知识）

Python 里函数和普通值一样，可以赋值、当参数传、当返回值返回（≈ JS 高阶函数 / React HOC）：

```python
def apply(func, text):        # 函数作为参数
    return func(text)

def make_exclaimer(func):     # 函数作为返回值
    def wrapped(text):
        return func(text) + " ！！！"
    return wrapped

loud_shout = make_exclaimer(shout)
print(loud_shout.__name__)    # wrapped ← 包了一层后原函数名丢了
```

### 3. 装饰器：不修改原函数，给它「套一层」额外功能

**基本写法**：

```python
def log_call(func):
    @wraps(func)                      # 保留原函数的 __name__ / __doc__
    def wrapper(*args, **kwargs):     # *args/**kwargs 透传任意参数
        print(f"[log] 调用 {func.__name__}({args}, {kwargs})")
        return func(*args, **kwargs)  # 记得调用原函数并 return 它的返回值
    return wrapper

@log_call                             # 等价于 add = log_call(add)
def add(a: int, b: int) -> int:
    """两数相加"""
    return a + b

add(2, 3)                             # 先打印 [log] 调用 add((2, 3), {})，再返回 5
add.__name__                          # "add" ← @wraps 的功劳（不加会变成 "wrapper"）
```

拆解记忆：
1. 装饰器是一个**接收函数、返回新函数**的高阶函数
2. `@log_call` 写在 `def add` 上面，等价于 `add = log_call(add)`
3. 内层 `wrapper(*args, **kwargs)` 是真正替换 `add` 的函数：**调用前/后加点额外动作**（打印、计时……）再调用原函数
4. `functools.wraps(func)` 保留原函数名和文档，避免调试时全变成 `wrapper`（比如计时器要打印真实函数名）
5. 原函数的返回值一定要 `return` 出去，否则调用方拿到 `None`

**带参数的装饰器**（三层函数：外层收装饰器参数 → 中层收被装饰函数 → 内层是替换逻辑）：

```python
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

@repeat(3)                 # 等价于 greet = repeat(3)(greet)
def greet(name):
    print(f"你好，{name}")

greet("小明")               # 你好，小明 ×3
```

**常见用途**：日志、计时、重试（第 6 周 D29 会用）、权限校验、缓存 `@lru_cache`。
JS 对照：`@decorator` 语法糖 ≈ `withLog(Component)` 这种 HOC / `add = logCall(add)`。

### 4. 上下文管理器：`with` 语句背后的协议

前几天用的 `with open(path) as f:` 会自动关闭文件，靠的就是上下文管理器。

**方式一：类实现 `__enter__` / `__exit__`**

```python
class Timer:
    def __enter__(self):                  # 进入 with 块时调用
        self.start = time.perf_counter()
        return self                       # 返回值绑定给 with ... as 后面的变量

    def __exit__(self, exc_type, exc_val, exc_tb):   # 退出 with 块时调用（即使块里出错也会调用）
        self.elapsed = time.perf_counter() - self.start
        print(f"[Timer] 耗时 {self.elapsed:.4f}s")
        # 返回 None / False：异常照常往外抛；返回 True 会吞掉异常（慎用）

with Timer() as t:
    sum(range(1_000_000))
print(t.elapsed)                          # 耗时（秒）
```

**方式二：`@contextmanager` + 生成器（更简洁）**

```python
from contextlib import contextmanager

@contextmanager
def timer_block(label: str):
    start = time.perf_counter()
    try:
        yield                             # yield 之前的代码 ≈ __enter__；yield 之后的代码 ≈ __exit__
    finally:
        elapsed = time.perf_counter() - start
        print(f"[timer] {label} 耗时 {elapsed:.4f}s")

with timer_block("计算 1..1000000"):
    sum(range(1_000_000))
```

- `with` 块可以保证「进来做准备、离开必清理」（关文件、释放锁/连接、计时）
- `try / finally` 保证块里抛异常时退出逻辑也会执行
- `@contextmanager` + `try / except` 还能用来吞掉指定异常（加练题 8）

### 5. 三者关系小结

| 特性 | 解决什么问题 | 典型场景 |
|---|---|---|
| 生成器 `yield` | 按需产出序列，省内存 | LLM 流式输出、分页、大文件逐行读 |
| 装饰器 `@xxx` | 给函数套一层通用逻辑 | 日志、计时、重试、缓存 |
| 上下文管理器 `with` | 进出代码块自动准备 / 清理 | 关文件、释放连接、计时 |

---

## 三、演示代码运行结果（advanced_demo.py）

```
[1, 4, 9, 16, 25]
generator
1
4
1 4 9
[0, 2, 4, 6, 8]
<generator object <genexpr> at 0x00000259369ACFB0>
0 2
[4, 6, 8]
[1, 2, 3, 4, 5]
13
HELLO!
hello...
HI! ！！！
wrapped
[log] 调用 add((2, 3), {})
5
add 两数相加
你好，小明
你好，小明
你好，小明
[timer] slow_sum 耗时 0.2003s
5050
[Timer] 耗时 0.0141s
Timer
sum = 499999500000
[timer] 计算 1..1000000 耗时 0.0139s
异常被吞掉，程序继续执行
```

> 0x 开头的地址和耗时数字每次运行会略有不同。

---

## 四、今日练习：计时装饰器 + 分页生成器（`day08/practice.py`）

`run_demo()` 和 `--check` 自动检查已经写好，**需要补全 6 个 TODO**：

1. `paginate(items, page_size)`（**分页生成器**）：每次 `yield` 一页（`list` 切片）；`page_size <= 0` 时 `raise ValueError("page_size 必须是正整数")`
   - 提示：`for i in range(0, len(items), page_size): yield items[i:i + page_size]`
2. `flatten(nested)`：展平嵌套列表，逐个 `yield`（提示：`for sub in nested: yield from sub`）
3. `take(iterable, n)`：从任意可迭代对象取前 `n` 个逐个 `yield`（不转成列表；要能配合无限序列 `count(0)` 使用）
4. `timer(func)`（**计时装饰器**）：调用时打印 `[timer] {函数名} 耗时 {耗时:.4f}s` 并返回原函数结果
   - 用 `time.perf_counter()` 计时；`@wraps(func)` 已写好不要删
   - 结构：`start = time.perf_counter()` → `result = func(*args, **kwargs)` → 算耗时并打印 → `return result`
5. `repeat(times)`：带参数的装饰器，把被装饰函数调用 `times` 次，返回最后一次的结果
6. `timer_block(label)`：用 `@contextmanager` + `yield` 实现的计时上下文管理器，退出时打印 `[timer] {label} 耗时 {耗时:.4f}s`；用 `try / finally` 保证块内出错也打印

**预期运行效果**（补全后）：

```
$ uv run day08/practice.py
── 分页 ──
第 1 页（10 人）：['学生01', '学生02', '学生03', '学生04', '学生05', '学生06', '学生07', '学生08', '学生09', '学生10']
第 2 页（10 人）：['学生11', '学生12', '学生13', '学生14', '学生15', '学生16', '学生17', '学生18', '学生19', '学生20']
第 3 页（3 人）：['学生21', '学生22', '学生23']
── 展平 ──
[1, 2, 3, 4, 5, 6]
── 取前 5 个（无限序列 count）──
[0, 1, 2, 3, 4]
── 计时装饰器 ──
[timer] slow_sum 耗时 0.20xx s
结果： 5050
── 带参数装饰器 repeat ──
你好
你好
你好
── 上下文管理器计时 ──
[timer] 计算 1..1000000 耗时 0.0xxx s
结果： 499999500000
```

```bash
$ uv run day08/practice.py --check
[OK] 1.1 基本分页
...（共 19 项，补全后应全部 [OK]）
```

**加练**（`extra_practice.py`，8 题）：生成器表达式 / 倒数生成器 / 过滤偶数 / 累计和生成器 / 日志装饰器 `@log_call` / 带参数装饰器 `@prefix` / 上下文管理器类 `Timer`（`__enter__` + `__exit__`） / `@contextmanager` 吞掉 `ValueError`

---

## 五、验收标准

- [ ] 能写出生成器函数，说清 `yield` 的「产出并暂停」和 `next()` / `for` 的关系
- [ ] 知道生成器表达式和列表推导式的区别（惰性、省内存、只能消费一次）
- [ ] 会写带 `@wraps` 的装饰器，知道 `@xxx` 等价于 `函数 = xxx(函数)`
- [ ] 会写带参数的装饰器（三层函数结构）
- [ ] 会用类（`__enter__` / `__exit__`）和 `@contextmanager` 两种方式写上下文管理器
- [ ] `uv run day08/practice.py` 输出与预期一致，`uv run day08/practice.py --check` 全部 `[OK]`
- [ ] `uv run day08/extra_practice.py` 全部 `[OK]`

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

---

## 七、明日预告：Day 9 · 异步 asyncio

- `async/await`、`asyncio.gather`、超时；对比 JS Promise
- 验收产出：并发执行 3 个模拟延迟任务并计时
