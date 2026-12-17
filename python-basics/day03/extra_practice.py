"""
Day 3 加练：容器与推导式（由易到难，共 9 题）

运行方式（在 python-basics 目录下）：
    uv run day03/extra_practice.py

把每个 TODO 里的 None 换成你的代码，再运行查看 [OK] / [X]。
建议顺序：先做 1~3（热身）→ 4~6（基础）→ 7~8（中等）→ 第 9 题（挑战）。
卡住就看每题下面的「提示」，或者翻 containers_demo.py 对应段落。
"""


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 题 1（热身）：list 基础操作 ══════════════
print("── 题 1：list 基础 ──")
nums = [3, 1, 4, 1, 5, 9, 2, 6]

q1a = nums[0:3]  # 取 nums 的前 3 个元素
q1b = nums[-1]  # 取 nums 的最后一个元素
q1c = len(nums)  # 取 nums 的长度

check("1.1 前三个元素", q1a, [3, 1, 4])
check("1.2 最后一个元素", q1b, 6)
check("1.3 长度", q1c, 8)
# 提示：切片 nums[0:3]、负数索引 nums[-1]、len(nums)


# ══════════════ 题 2（热身）：dict 基础操作 ══════════════
print("── 题 2：dict 基础 ──")
user = {"name": "Alice", "age": 18}

q2a = user["name"]
q2b = user.get("email", "未填写")
# 给 user 添加键 "city"，值为 "北京"（直接写一行赋值语句）
user["city"] = "北京"
# 删除 user 中的 "age"（用 del 或 pop）
del user["age"]

check("2.1 取 name", q2a, "Alice")
check("2.2 安全取 email", q2b, "未填写")
check("2.3 添加 city", user.get("city"), "北京")
check("2.4 删除 age", "age" in user, False)
# 提示：user["name"]、user.get("email", "未填写")、user["city"] = "北京"、del user["age"]


# ══════════════ 题 3（热身）：set 去重与集合运算 ══════════════
print("── 题 3：set ──")
a = [1, 2, 2, 3, 3, 3]
b = [2, 3, 4]

q3a = set(a)
q3b = set(a) & set(b) # a 和 b 的交集
q3c = set(a) | set(b) # a 和 b 的并集

check("3.1 a 去重", q3a, {1, 2, 3})
check("3.2 交集", q3b, {2, 3})
check("3.3 并集", q3c, {1, 2, 3, 4})
# 提示：set(a)、set(a) & set(b)、set(a) | set(b)


# ══════════════ 题 4（基础）：for 循环遍历 dict ══════════════
print("── 题 4：for 循环遍历 ──")
scores = {"张三": 85, "李四": 92}

q4 = []  
for i, v in scores.items():
    q4.append(f"{i}：{v}")


check("4.1 循环生成列表", q4, ["张三：85", "李四：92"])


# ══════════════ 题 5（基础）：列表推导式 ══════════════
print("── 题 5：列表推导式 ──")
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

q5a = [n ** 2 for n in nums]  # TODO：用列表推导式得到每个数的平方
q5b = [n for n in nums if n % 2 == 0]
q5c = [n for n in nums if n > 5]

check("5.1 平方", q5a, [1, 4, 9, 16, 25, 36, 49, 64, 81, 100])
check("5.2 偶数", q5b, [2, 4, 6, 8, 10])
check("5.3 大于 5", q5c, [6, 7, 8, 9, 10])
# 提示：[n ** 2 for n in nums]、[n for n in nums if ???]


# ══════════════ 题 6（基础）：字典推导式 ══════════════
print("── 题 6：字典推导式 ──")
names = ["Tom", "Jerry", "Ann"]

q6 = {name: len(name) for name in names}

check("6.1 名字长度字典", q6, {"Tom": 3, "Jerry": 5, "Ann": 3})
# 提示：{name: ??? for name in names}（对照 demo 里的 name_len）


# ══════════════ 题 7（中等）：单词计数 ══════════════
print("── 题 7：单词计数 ──")
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]

counts = {}  # TODO：用 for 循环统计每个单词出现的次数，结果存进 counts
# 提示：
for w in words:
    counts[w] = counts.get(w, 0) + 1
#   理解不了就先想：如果 counts 里没有 w，get 返回 0，加 1 就是 1；
#   如果已经有了，get 返回当前次数，加 1 就是新次数。

check("7.1 单词计数", counts, {"apple": 3, "banana": 2, "cherry": 1})


# ══════════════ 题 8（中等）：sorted 与 max ══════════════
print("── 题 8：排序与最高分 ──")
students = {"张三": 85, "李四": 92, "王五": 78}

q8a = sorted(students.items(),key=lambda item: item[1],reverse=True)
q8b = max(students, key=lambda name: students[name])

check("8.1 按分数降序", q8a, [("李四", 92), ("张三", 85), ("王五", 78)])
check("8.2 最高分姓名", q8b, "李四")


# ══════════════ 题 9（挑战）：综合 ══════════════
print("── 题 9：综合挑战 ──")
# 继续用第 7 题的 counts：找出出现次数最多的前 2 个单词（只要单词名）
a = sorted(counts.items(), key=lambda item: item[1],reverse=True)
b = a[:2]
print(b)
top2 = [n[0] for n in b]

# 拆解步骤：
#   第 1 步：把 counts.items() 按次数从高到低排序（参考题 8）
#   第 2 步：取排序后的前 2 项 → 用切片 [:2]
#   第 3 步：从 [(单词, 次数), ...] 里只取单词名 → 可以用列表推导式
# 也可以先不写在一行里，分几个中间变量写，清楚最重要

check("9.1 出现次数前 2 的单词", top2, ["apple", "banana"])
