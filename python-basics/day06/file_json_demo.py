"""
Day 6 演示：文件读写、pathlib、JSON、异常处理

运行方式（在 python-basics 目录下）：
    uv run day06/file_json_demo.py

会在 day06/demo_data/ 下生成演示文件（可反复运行，会覆盖）。
"""

import json
from pathlib import Path

# ───────────── 1. with open 读写文本文件 ─────────────
# 数据目录：放在本脚本同级目录下，不依赖你在哪个目录运行命令
data_dir = Path(__file__).resolve().parent / "demo_data"
data_dir.mkdir(exist_ok=True)          # 目录不存在就创建；存在也不报错

notes_path = data_dir / "notes.txt"     # pathlib 的 / 用来拼接路径（≈ node:path.join）

# "w" 写入（会覆盖原文件），encoding="utf-8" 避免中文乱码
with open(notes_path, "w", encoding="utf-8") as f:
    f.write("第一行：你好，文件！\n")
    f.write("第二行：Day 6\n")

# "r" 读取
with open(notes_path, encoding="utf-8") as f:
    content = f.read()
print(content.strip())
# with 块结束时文件会自动关闭（相当于 try/finally 里 close）

# ───────────── 2. pathlib 常用操作（比 os.path 更现代） ─────────────
print(notes_path.exists())        # True
print(notes_path.name)            # notes.txt
print(notes_path.suffix)          # .txt
print(notes_path.parent.name)     # demo_data
print(notes_path.read_text(encoding="utf-8").splitlines())  # 按行拆成列表

# ───────────── 3. json：Python 对象 ⇄ JSON 字符串 ─────────────
student = {"name": "张三", "age": 20, "skills": ["Python", "JS"], "active": True}

# ensure_ascii=False：中文原样输出，不转成 \uXXXX
json_text = json.dumps(student, ensure_ascii=False, indent=2)
print(json_text)

# JSON 字符串 → Python 对象（dict / list 等）
parsed = json.loads(json_text)
print(parsed["name"], parsed["skills"][0])   # 张三 Python

# 写 JSON 文件 / 读 JSON 文件
json_path = data_dir / "students.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(student, f, ensure_ascii=False, indent=2)

with open(json_path, encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded == student)          # True

# ───────────── 4. try / except：捕获异常，不让程序崩溃 ─────────────
try:
    number = int("abc")           # 会抛 ValueError
    print(number)
except ValueError as e:
    print(f"转换失败：{e}")

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"除零错误：{e}")

# 文件不存在 → FileNotFoundError
try:
    Path("不存在的文件.txt").read_text(encoding="utf-8")
except FileNotFoundError:
    print("文件不存在，已捕获 FileNotFoundError")

# 字典键不存在 → KeyError
d = {"a": 1}
try:
    print(d["b"])
except KeyError as e:
    print(f"键不存在：{e}")

# try / except / else / finally：else 没异常时执行，finally 无论怎样都执行
try:
    n = int("42")
except ValueError:
    print("转换失败")
else:
    print(f"转换成功：{n}")
finally:
    print("finally：不管成不成功都会执行")

# 一次捕获多种异常（用元组）
def to_number(text):
    try:
        return int(text)
    except (ValueError, TypeError):
        return None

print(to_number("12"), to_number("abc"), to_number(None))  # 12 None None

# ───────────── 5. 主动 raise 与自定义异常 ─────────────
class ScoreError(Exception):
    """自定义异常：分数不合法时抛出（继承 Exception 即可）"""


def check_score(score):
    if score < 0 or score > 100:
        raise ScoreError(f"分数 {score} 超出范围 0~100")
    return score


try:
    check_score(120)
except ScoreError as e:
    print(f"捕获自定义异常：{e}")

print(check_score(95))            # 95
