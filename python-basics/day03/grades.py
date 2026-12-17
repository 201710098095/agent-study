"""
Day 3 练习：学生成绩统计（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day03/grades.py

需求：给定存有学生成绩的 dict，输出以下统计结果：
    1. 所有学生姓名（用「、」连接）
    2. 平均分（保留 1 位小数）
    3. 最高分的学生姓名和分数
    4. 所有学生按分数从高到低排序后输出
    5. 用列表推导式得出「优秀学生」名单（分数 >= 85）

预期输出（参考）：
    学生名单：张三、李四、王五、赵六、钱七
    平均分：86.6
    最高分：李四（92 分）
    成绩排名：
      1. 李四：92 分
      2. 赵六：90 分
      3. 钱七：88 分
      4. 张三：85 分
      5. 王五：78 分
    优秀学生（>=85）：张三、李四、赵六、钱七
"""

scores = {"张三": 85, "李四": 92, "王五": 78, "赵六": 90, "钱七": 88}

# TODO 1：得到学生姓名列表
# 提示：scores.keys() 返回所有键，用 list() 转成列表
names = list(scores.keys())

# TODO 2：计算平均分
# 提示：sum(scores.values()) 求和，len(scores) 是人数
avg = sum(scores.values()) / len(scores)

# TODO 3：找出最高分的学生
# 提示：遍历 scores.items()（每次拿到 name, score），用变量记录当前最高分
top_name  = max(scores, key=lambda name: scores[name])  # 直接用 max 找最高分的姓名
top_score = scores[top_name]

# TODO 4：按分数从高到低排序
# 提示：sorted(scores.items(), key=lambda item: item[1], reverse=True)
#       item 是 (姓名, 分数) 这样的元组，item[1] 就是分数
ranking = sorted(scores.items(), key=lambda item: item[1], reverse=True)

# TODO 5：用列表推导式筛选出优秀学生（分数 >= 85），结果为姓名列表
# 提示：[name for name, score in scores.items() if 条件]
excellent = [name for name, score in scores.items() if score >=85]

# ───────────── 输出部分（补全 TODO 后即可运行查看） ─────────────
print(f"学生名单：{'、'.join(names)}")
print(f"平均分：{avg:.1f}")
print(f"最高分：{top_name}（{top_score} 分）")
print("成绩排名：")
for i, (name, score) in enumerate(ranking, start=1):
    print(f"  {i}. {name}：{score} 分")
print(f"优秀学生（>=85）：{'、'.join(excellent)}")
