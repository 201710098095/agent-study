"""
Day 1：第一个 Python 脚本

运行方式（在 python-basics 目录下）：
    uv run day01/hello.py

学习目标：
    1. 能运行 Python 脚本
    2. 认识 print / 变量 / f-string（对照 JS 的 console.log / let / 模板字符串）
    3. 理解 Python 用「缩进」划分代码块，而不是 JS 的 {}
"""

# print 就像 console.log
print("Hello, Agent 开发！")

# 变量：不需要 let / const，直接写名字就行
name = "李天锷"
day = 1
# f-string（f"..."）≈ JS 模板字符串 `你好，${name}！`
print(f"你好，{name}！这是你学习 Python 的第 {day} 天。")

goal = "在 10 周内学会 Agent 开发"
print(f"我要{goal}")

# ───────────── 缩进语法 ─────────────
# JS：用花括号 {} 表示一个代码块
# Python：用「冒号 + 缩进（推荐 4 个空格）」表示代码块，同一块缩进必须一致
score = 85

if score >= 60:
    print("及格啦")       # 缩进了 → 属于 if 分支内部
else:
    print("不及格，加油")  # 缩进了 → 属于 else 分支内部

# for 循环也一样：range(3) 产生 0, 1, 2（类似 [0, 1, 2]）
for i in range(3):
    print(f"第 {i + 1} 次循环")
# ↑ 缩进结束

print("循环结束 —— 这一行没有缩进，所以不在循环体内")

for i in range(5):
    print("*" * (i + 1))
