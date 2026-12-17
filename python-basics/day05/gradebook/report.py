"""
gradebook.report：报告格式化模块

只负责把数据拼成文本，不做统计计算（职责分离）。
main.py 会 import 本模块的 format_report。
"""


def format_report(names, avg, top_name, top_score, ranking, excellent):
    """把各项统计结果拼成完整报告文本（字符串）"""
    lines = [
        "=== 成绩报告 ===",
        f"学生名单：{'、'.join(names)}",
        f"平均分：{avg:.1f}",
        f"最高分：{top_name}（{top_score} 分）",
        "成绩排名：",
    ]
    for i, (name, score) in enumerate(ranking, start=1):
        lines.append(f"  {i}. {name}：{score} 分")
    lines.append(f"优秀学生（>=85）：{'、'.join(excellent)}")
    return "\n".join(lines)
