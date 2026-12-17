"""
Day 2 演示：类型、字符串与类型转换

运行方式（在 python-basics 目录下）：
    uv run day02/types_demo.py

这是给你看和改的演示代码，对应文档里的每个知识点。
"""

# ───────────── 1. 基本类型（对照 JS 的 typeof） ─────────────
name = "Agent"      # str  字符串
age = 1             # int  整数（JS 里没有单独的 int，只有 number）
height = 1.75       # float 浮点数（小数）
is_fun = True       # bool 布尔值 —— 注意首字母大写！JS 是 true/false
nothing = None      # None 空值 —— 相当于 JS 的 null / undefined 合一

print(type(name), type(age), type(height), type(is_fun), type(nothing))

# ───────────── 2. 字符串常用操作 ─────────────
s = "  Hello Python  "
print(len(s))                 # 16：字符串长度（JS 用 s.length）
print(repr(s.strip()))        # 去掉首尾空格 → 'Hello Python'
print(s.strip().lower())      # 转小写（JS: .toLowerCase()）
print(s.strip().upper())      # 转大写（JS: .toUpperCase()）
print("a-b-c".replace("-", "+"))  # 替换

word = "Python"
print(word[0])       # 索引取字符 → P（和 JS 一样）
print(word[0:3])     # 切片 → Pyt（左闭右开，和 JS slice(0, 3) 一样）
print(word[-1])      # 负数索引 → n（从末尾数第一个，JS 没有）

# ───────────── 3. f-string 格式化 ─────────────
bmi = 22.857142857
print(f"{bmi}")          # 直接输出
print(f"{bmi:.2f}")      # 保留 2 位小数 → 22.86（≈ JS 的 bmi.toFixed(2)）

# ───────────── 4. 类型转换（input 的结果都是 str，必须转换！） ─────────────
print(int("123") + 1)     # str → int → 124
print(float("1.75"))      # str → float → 1.75
print(str(123) + "岁")    # int → str → "123岁"（不转直接用 + 会报错）
print(int(3.99))          # float → int 直接截断 → 3（不是四舍五入）

# ───────────── 5. 运算符小坑 ─────────────
print(10 / 2)     # 5.0  ← 除法永远返回 float（和 JS 一样）
print(10 // 3)    # 3    ← 整除（JS 没有这个运算符）
print(10 % 3)     # 1    ← 取余（和 JS 一样）
print(2 ** 3)     # 8    ← 幂运算（和 JS 的 ** 一样）

# ───────────── 动手改一改 ─────────────
# 试试把 print(f"{bmi: .3f}") 改成保留 3 位小数，
# 再试试 int("abc") 会报什么错（ValueError），把报错信息记到笔记里。
