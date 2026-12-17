"""
gradebook.stats：统计函数模块

把 Day 3 的成绩统计（grades.py）和 Day 4 的工具函数（tools.py）拆到这里，
让 main.py 通过 import 使用。
"""


def average(scores):
    """
    返回平均分
    例：average({"张三": 85, "李四": 92}) -> 88.5
    提示：Day 3 写过：sum(scores.values()) / len(scores)
    """
    # TODO 1：计算并返回平均分
    return sum(scores.values()) / len(scores)


def top_student(scores):
    """
    返回最高分学生的 (姓名, 分数) 元组
    例：top_student({"张三": 85, "李四": 92}) -> ("李四", 92)
    提示：Day 4 tools.py 的 stats 返回过元组；这里可复用 Day 3 的 max 写法
    """
    top_name = max(scores, key=lambda name: scores[name])
    return top_name, scores[top_name]


def ranking(scores):
    """
    按分数从高到低返回 [(姓名, 分数), ...]
    例：ranking({"张三": 85, "李四": 92}) -> [("李四", 92), ("张三", 85)]
    """
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)


def excellent(scores, threshold=85):
    """
    返回分数 >= threshold 的学生姓名列表（用列表推导式）
    例：excellent({"张三": 85, "李四": 92, "王五": 78}) -> ["张三", "李四"]
    """
    # TODO 2：用列表推导式筛选出分数 >= threshold 的姓名
    return [name for name, score in scores.items() if score >= threshold]
