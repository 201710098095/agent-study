"""
Day 4 演示：函数、默认参数、*args / **kwargs、lambda、作用域

运行方式（在 python-basics 目录下）：
    uv run day04/functions_demo.py
"""

# ───────────── 1. 定义与调用函数（≈ JS function） ─────────────
def greet(name):
    """函数文档字符串（docstring）：说明函数作用，可选但推荐"""
    return f"你好，{name}"


print(greet("张三"))


# ───────────── 2. 默认参数 ─────────────
def greet2(name, greeting="你好"):
    return f"{greeting}，{name}"


print(greet2("李四"))                 # 不传 greeting，使用默认值
print(greet2("王五", "早上好"))        # 传了就用传入的值
# ⚠️ 坑：默认值不要用可变对象（如 [] / {}），所有调用会共用同一个列表
# def add_item(item, bucket=[]):   # 错误示范
#     bucket.append(item)
#     return bucket


# ───────────── 3. 返回多个值（本质是元组，Day 3 讲过） ─────────────
def min_max(numbers):
    return min(numbers), max(numbers)   # 返回元组


low, high = min_max([3, 1, 4, 1, 5])    # 解包
print(low, high)


# ───────────── 4. *args：接收任意多个位置参数（打包成元组） ─────────────
def sum_all(*args):
    return sum(args)


print(sum_all(1, 2, 3))          # 6
print(sum_all(1, 2, 3, 4, 5))    # 15
print(sum_all())                 # 0


# ───────────── 5. **kwargs：接收任意多个关键字参数（打包成字典） ─────────────
def describe_person(**kwargs):
    for key, value in kwargs.items():
        print(f"  {key} = {value}")


describe_person(name="张三", age=20, city="上海")


# ───────────── 6. lambda 匿名函数：只有一个表达式的小函数 ─────────────
# ≈ JS 的箭头函数 item => item[1]
square = lambda n: n ** 2
print(square(5))                 # 25
# 常见用法：作为 key 传给 sorted / max / min
print(sorted([3, 1, 2]))                                     # [1, 2, 3]
print(sorted(["Tom", "Alice", "Bob"], key=lambda s: len(s))) # ['Tom', 'Bob', 'Alice']
# 与 map / filter 配合（理解即可，Python 里更常用推导式）
print(list(map(lambda n: n ** 2, [1, 2, 3])))          # [1, 4, 9]
print(list(filter(lambda n: n % 2 == 0, [1, 2, 3, 4]))) # [2, 4]


# ───────────── 7. 作用域：函数内外的变量互不干扰 ─────────────
x = "全局变量"


def show_scope():
    x = "局部变量"      # 函数内的 x 是新的局部变量，不影响外面的 x
    print(x)


show_scope()
print(x)                # 仍然是 "全局变量"
# 函数内想读全局变量直接读；想修改全局变量需要 global 关键字（一般不建议用）


# ───────────── 8. 类型注解（写 Agent 时会大量见到） ─────────────
def add(a: int, b: int) -> int:
    return a + b


print(add(2, 3))
