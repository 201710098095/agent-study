# Day 4：流程控制与函数

- **日期**：2026-12-17
- **所属阶段**：第 1 周 · Python 基础 I
- **今日目标**：会定义/调用函数，掌握默认参数、`*args` / `**kwargs`、`lambda` 与作用域
- **验收产出**：写出 5 个带自动验证的小工具函数（`python-basics/day04/tools.py`）

---

## 一、今日文件

```
python-basics/day04/
├── functions_demo.py    ← 演示代码（看 + 改，运行：uv run day04/functions_demo.py）
├── tools.py             ← 今日练习（补全 5 个函数，运行：uv run day04/tools.py）
└── extra_practice.py    ← 加练 8 题（运行：uv run day04/extra_practice.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day04/functions_demo.py
uv run day04/tools.py
uv run day04/extra_practice.py
```

---

## 二、知识点详解

### 1. 定义与调用函数（对照 JS）

```python
def greet(name):            # ≈ JS: function greet(name) {
    """文档字符串"""          #    函数说明（可选）
    return f"你好，{name}"   # ≈ JS: return `你好，${name}`

greet("张三")                # 调用 → "你好，张三"
```

- 用 `def` + 冒号 + 缩进，和 `if` / `for` 一样靠缩进表示函数体
- **没有 `return` 的函数返回 `None`**（JS 返回 `undefined`）
- 参数不需要写类型也可以；`def add(a: int, b: int) -> int:` 是类型注解，只做提示，不影响运行（Agent 代码里非常常见）

### 2. 默认参数

```python
def greet2(name, greeting="你好"):
    return f"{greeting}，{name}"

greet2("李四")            # "你好，李四"
greet2("王五", "早上好")   # "早上好，王五"
```

> ⚠️ **默认参数坑**：默认值不要用可变对象（`[]`、`{}`），因为所有调用会共用同一个对象。
> ```python
> def add_item(item, bucket=[]):   # ❌ 错误示范
>     bucket.append(item)
>     return bucket
> ```
> 需要的话写 `bucket=None`，函数内再判断。

### 3. 返回多个值（元组，Day 3 学过）

```python
def min_max(numbers):
    return min(numbers), max(numbers)   # 实际返回一个元组 (最小, 最大)

low, high = min_max([3, 1, 4, 1, 5])    # 解包
```

### 4. `*args`：接收任意多个位置参数

```python
def sum_all(*args):      # args 是元组，装着所有传入的参数
    return sum(args)

sum_all(1, 2, 3)         # 6
sum_all()                # 0
```

≈ JS 的 `function sumAll(...args)`。

### 5. `**kwargs`：接收任意多个关键字参数

```python
def describe_person(**kwargs):        # kwargs 是字典
    for key, value in kwargs.items():
        print(f"  {key} = {value}")

describe_person(name="张三", age=20, city="上海")
```

≈ JS 的 `function f(options)` 里收到 `{name, age, city}`。
调用 LLM API 时 `client.messages.create(**params)` 这种写法很常见。

### 6. `lambda` 匿名函数

```python
square = lambda n: n ** 2        # ≈ JS: const square = n => n ** 2
square(5)                        # 25
```

规则：`lambda 参数: 表达式`，只能写一个表达式（不能写语句块）。
**最常见用途**：作为 `key` 传给 `sorted` / `max` / `min`：

```python
sorted(["Tom", "Alice", "Bob"], key=lambda s: len(s))   # 按长度排序
max(words, key=lambda w: len(w))                         # 最长的单词
```

这就解释了 Day 3 的 `sorted(..., key=lambda item: item[1], reverse=True)`。
和 `map` / `filter` 也能配合，但 Python 里列表推导式更常用：

```python
list(map(lambda n: n ** 2, [1, 2, 3]))            # [1, 4, 9]
list(filter(lambda n: n % 2 == 0, [1, 2, 3, 4]))  # [2, 4]
```

### 7. 作用域

```python
x = "全局变量"

def show_scope():
    x = "局部变量"      # 函数内重新赋值 = 新建局部变量
    print(x)

show_scope()            # 局部变量
print(x)                # 全局变量（外层不受影响）
```

- 函数内**可以直接读**全局变量
- 函数内想**修改**全局变量需要 `global` 关键字，一般不推荐
- 函数内没找到的变量会向外层查找（LEGB：局部 → 外层函数 → 全局 → 内置）

---

## 三、演示代码运行结果（functions_demo.py）

```
你好，张三
你好，李四
早上好，王五
1 5
6
15
0
  name = 张三
  age = 20
  city = 上海
25
[1, 2, 3]
['Tom', 'Bob', 'Alice']
[1, 4, 9]
[2, 4]
局部变量
全局变量
5
```

---

## 四、今日练习：5 个小工具函数（`day04/tools.py`）

每个函数都已写好说明和验证代码，只需补全函数体（把 `return None` 换掉）：

| # | 函数 | 考察点 | 示例 |
|---|---|---|---|
| 1 | `greet(name, greeting="你好")` | 默认参数 + f-string | `greet("张三")` → `"你好，张三"` |
| 2 | `sum_all(*args)` | `*args` | `sum_all(1, 2, 3)` → `6` |
| 3 | `build_profile(**kwargs)` | `**kwargs` + join | `build_profile(name="张三", age=20)` → `"name=张三、age=20"` |
| 4 | `safe_divide(a, b)` | 条件 + 提前 return | `safe_divide(10, 0)` → `None` |
| 5 | `stats(numbers)` | 返回多个值（元组） | `stats([4, 2, 8])` → `(2, 8, 4.67…)` |

**加练**（`extra_practice.py`，8 题，由易到难）：
定义函数 → 默认参数 → 返回多值 → `*args` → `**kwargs` → `lambda` → `sorted(..., key=lambda...)` → `max(..., key=lambda...)`

**完成情况**（✅ 2026-12-17 验收通过）：
- [x] 工具 1~5 补全，`uv run day04/tools.py` 全部 `[OK]`（12/12）
- [x] 加练 1~8 题全部 `[OK]`（9/9）

完成后的核心代码（`day04/tools.py`）：

```python
def greet(name, greeting="你好"):
    return f"{greeting}，{name}"

def sum_all(*args):
    return sum(args)

def build_profile(**kwargs):
    parts = []
    for key, value in kwargs.items():
        parts.append(f"{key}={value}")
    return "、".join(parts)

def safe_divide(a, b):
    if b != 0:
        return a / b
    return None

def stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)
```

验收点评：
- 5 个工具函数全部一次通过，默认参数、`*args`、`**kwargs`、条件提前 return、元组多返回值都用对了
- `build_profile` 先 append 再 `join`，避免字符串反复拼接，是正确的习惯
- `safe_divide` 用 `if b != 0` 分支也正确；更常见的写法是先挡异常情况再走主流程：`if b == 0: return None` 然后 `return a / b`，可读性略好
- 加练题 3 写的是 `items[len(items) - 1]`，可以用 Day 3 学的负数索引简化为 `items[-1]`
- 加练题 7/8 用 `sorted(..., key=lambda item: len(item))`、`max(..., key=lambda item: len(item))` 完全正确
- 解释默认参数可变对象坑时你已经理解：Python 默认值在 `def` 时求值一次、所有调用共享，所以要用 `None` 占位

---

## 五、验收标准

- [x] 能区分「定义函数」和「调用函数」，知道没写 `return` 会返回 `None`
- [x] 能说出默认参数的坑（为什么默认值不能用 `[]`）
- [x] 能解释 `*args` 和 `**kwargs` 分别把参数打包成什么类型
- [x] 能看懂 `key=lambda ...` 的含义，并用它写 `sorted` / `max`
- [x] `uv run day04/tools.py` 全部 `[OK]`

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

- **默认参数可变对象坑**：Python 的默认值只在 `def` 执行时创建一次，所有调用共享同一个对象。`def f(bucket=[])` 会导致第二次调用拿到上次 `append` 的结果；正确写法是 `bucket=None` + 函数内 `if bucket is None: bucket = []`。JS 的默认参数每次调用重新求值，所以 JS 没有这个坑
- **lambda 与 key**：`sorted(words, key=lambda w: len(w))` / `max(words, key=lambda w: len(w))`——`key` 的作用是告诉排序/取最值函数「按什么比较」，Day 3 的 `sorted(scores.items(), key=lambda item: item[1], reverse=True)` 同理

---

## 七、明日预告：Day 5 · 模块与依赖

- `import`、`from ... import ...`、别名
- 自定义模块与包、`__init__.py`
- `if __name__ == "__main__"` 的作用
- `uv add` / `pyproject.toml` / `uv.lock` 依赖管理（对照 package.json）
- 验收产出：把前 4 天代码拆成多文件项目并跑通（`day05/gradebook/`）
