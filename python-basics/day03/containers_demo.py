"""
Day 3 演示：list / tuple / dict / set 与推导式

运行方式（在 python-basics 目录下）：
    uv run day03/containers_demo.py
"""

# ───────────── 1. list 列表 ≈ JS 数组 ─────────────
fruits = ["apple", "banana", "cherry"]
print(fruits[0])       # apple
print(fruits[-1])      # cherry   ← 负数索引：从末尾数
print(fruits[0:2])     # ['apple', 'banana'] ← 切片，左闭右开
print(len(fruits))     # 3

fruits.append("date")           # 尾部追加（JS: push）
fruits.insert(0, "avocado")     # 指定位置插入
fruits.remove("banana")         # 按值删除
last = fruits.pop()             # 弹出并返回末尾元素
fruits[0] = "mango"             # 修改
print(fruits)
print("apple" in fruits)        # True ← in 判断是否存在（JS: includes）

# ───────────── 2. tuple 元组：不可变 ─────────────
point = (3, 5)
x, y = point            # 解包（JS: const [x, y] = point）
print(x, y)
# point[0] = 1          ← 会报错 TypeError：tuple 创建后不能修改

# ───────────── 3. dict 字典 ≈ JS Object / Map ─────────────
student = {"name": "张三", "score": 85, "age": 20}
print(student["name"])                  # 取值（键不存在会报 KeyError）
print(student.get("phone"))             # 安全取值，不存在返回 None
print(student.get("phone", "未填写"))    # 带默认值
student["score"] = 90                   # 修改 / 新增键
student["city"] = "上海"
del student["age"]                      # 删除
print(student)

print(student.keys())    # 所有键
print(student.values())  # 所有值
print(student.items())   # 键值对

# 遍历 dict 最常用的写法
for key, value in student.items():
    print(f"{key} = {value}")

# ───────────── 4. set 集合：自动去重 ─────────────
nums = [1, 2, 2, 3, 3, 3]
print(set(nums))        # {1, 2, 3}

a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)            # 交集 {2, 3}
print(a | b)            # 并集 {1, 2, 3, 4}
print(a - b)            # 差集 {1}
# 注意：空集合要写 set()，因为 {} 创建的是空字典

# ───────────── 5. 推导式：一行代替 map / filter ─────────────
numbers = [1, 2, 3, 4, 5, 6]
squares = [n ** 2 for n in numbers]            # ≈ numbers.map(n => n ** 2)
evens = [n for n in numbers if n % 2 == 0]     # ≈ numbers.filter(n => n % 2 === 0)
name_len = {name: len(name) for name in ["Tom", "Jerry"]}  # 字典推导式 {'Tom': 3, 'Jerry': 5}
print(squares)
print(evens) 
print(name_len)

# ───────────── 6. 常用内置函数 ─────────────
print(sum(numbers))             # 求和 → 21
print(max(numbers), min(numbers))  # 最大、最小
print(sorted([3, 1, 2]))        # 返回新列表 [1, 2, 3]
print(sorted(["Tom", "Alice", "Bob"], key=len))  # 按长度排序 → ['Tom', 'Bob', 'Alice']

# ───────────── 动手改一改 ─────────────
# 1. 试试 fruits[10] 会报什么错（IndexError），记到笔记里
# 2. 试试把 evens 改成「大于 3 的偶数」

evens = [ n for n in numbers if n % 2 == 0 and n > 3]
print(evens)  # 大于 3 的偶数 → [4, 6]
