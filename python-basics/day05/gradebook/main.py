"""
Day 5 练习入口：成绩报告（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day05/gradebook/main.py

任务：把 Day 3/4 的成绩统计代码拆成多文件项目 —— stats.py（统计）、
report.py（格式化）、main.py（入口）。你只需要在 main.py 里写 import
把模块组装起来，并把 stats.py 里两个 TODO 补全。

提示：补全前运行会报 NameError（因为还没导入函数），属正常现象。
"""

# TODO 1：从 stats 模块导入 average、top_student、ranking、excellent
# 提示：from stats import ...
from stats import average, top_student, ranking, excellent

# TODO 2：从 report 模块导入 format_report
# 提示：from report import ...
from report import format_report


scores = {"张三": 85, "李四": 92, "王五": 78, "赵六": 90, "钱七": 88}

if __name__ == "__main__":
    names = list(scores.keys())
    avg = average(scores)
    top_name, top_score = top_student(scores)
    ranked = ranking(scores)
    exc = excellent(scores)
    print(format_report(names, avg, top_name, top_score, ranked, exc))
