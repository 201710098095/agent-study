"""
Day 6 加练：JSON、文件读写与异常处理（共 8 题）

运行方式（在 python-basics 目录下）：
    uv run day06/extra_practice.py

把每个 TODO 里的 None 换成你的代码，再运行查看 [OK] / [X]。
卡住就看每题下面的「提示」，或者翻 file_json_demo.py 对应段落。
"""

import json
from pathlib import Path


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 题 1（热身）：json.loads ══════════════
print("── 题 1：json.loads ──")

data = json.loads('{"name": "Alice", "skills": ["Python", "JavaScript"]}')

# TODO 1：取出 skills 的第二个元素赋值给 q1
q1 = data["skills"][1]

check("1.1 skills[1]", q1, "JavaScript")


# ══════════════ 题 2（热身）：json.dumps 中文不转义 ══════════════
print("── 题 2：json.dumps ──")

# TODO 2：把 {"name": "张三"} 转成 JSON 字符串（中文原样输出，不转成 张...）
q2 = json.dumps({"name": "张三"}, ensure_ascii=False)

check("2.1 中文 JSON", q2, '{"name": "张三"}')


# ══════════════ 题 3（基础）：捕获 ValueError ══════════════
print("── 题 3：try / except ValueError ──")


def safe_int(text):
    """
    把 text 转成 int 返回；转不了（ValueError）就返回 None
    例：safe_int("42") -> 42；safe_int("abc") -> None
    """
    # TODO 3：用 try / except ValueError 实现
    try:
        return int(text)
    except ValueError: 
        return None


check("3.1 合法数字", safe_int("42"), 42)
check("3.2 非法文本", safe_int("abc"), None)


# ══════════════ 题 4（基础）：捕获 ZeroDivisionError ══════════════
print("── 题 4：try / except ZeroDivisionError ──")


def safe_div(a, b):
    """
    返回 a / b；b 为 0 时返回 None（用 try / except ZeroDivisionError）
    例：safe_div(10, 2) -> 5.0；safe_div(10, 0) -> None
    """
    # TODO 4：用 try / except ZeroDivisionError 实现
    try:
        return a / b
    except ZeroDivisionError:
        return None


check("4.1 正常除法", safe_div(10, 2), 5.0)
check("4.2 除零", safe_div(10, 0), None)


# ══════════════ 题 5（基础）：捕获 KeyError ══════════════
print("── 题 5：try / except KeyError ──")


def safe_get(d, key):
    """
    用 try / except 从字典 d 取值；键不存在（KeyError）返回 None
    例：safe_get({"a": 1}, "a") -> 1；safe_get({"a": 1}, "b") -> None
    """
    # TODO 5：用 try / except KeyError 实现（不要直接用 d.get）
    try:
        return d[key]
    except KeyError:
        return None


check("5.1 键存在", safe_get({"a": 1}, "a"), 1)
check("5.2 键不存在", safe_get({"a": 1}, "b"), None)


# ══════════════ 题 6（中等）：自定义异常 ══════════════
print("── 题 6：自定义异常 ──")


class InvalidAgeError(Exception):
    """自定义异常：年龄不合法（<0 或 >150）时抛出"""


def validate_age(age):
    """
    合法年龄（0 <= age <= 150）直接返回 age；
    否则 raise InvalidAgeError(f"年龄 {age} 不合法")
    """
    # TODO 6：补全校验逻辑
    if age < 0 or age > 150:
        raise InvalidAgeError(f"年龄 {age} 不合法")
    return age


try:
    validate_age(200)
    result_msg = "没抛异常"
except InvalidAgeError as e:
    result_msg = "捕获到 InvalidAgeError"

check("6.1 超范围抛异常", result_msg, "捕获到 InvalidAgeError")
check("6.2 正常年龄", validate_age(20), 20)


# ══════════════ 题 7（中等）：pathlib 写文件再读回 ══════════════
print("── 题 7：文件写入读取 ──")

tmp_txt = Path(__file__).resolve().parent / "_tmp_q7.txt"

# TODO 7：三步：
#   1) tmp_txt.write_text("你好，文件", encoding="utf-8")
#   2) q7 = tmp_txt.read_text(encoding="utf-8")
#   3) tmp_txt.unlink() 删除临时文件
tmp_txt.write_text("你好，文件", encoding="utf-8")
q7 = tmp_txt.read_text(encoding="utf-8")
tmp_txt.unlink()

check("7.1 写入再读回", q7, "你好，文件")


# ══════════════ 题 8（挑战）：安全读取 JSON 文件 ══════════════
print("── 题 8：安全读取 JSON 文件 ──")
tmp_json = Path(__file__).resolve().parent / "_tmp_q8.json"


def load_json_file(path):
    """
    读取 path 指向的 JSON 文件并返回内容；
    文件不存在（FileNotFoundError）或内容损坏（json.JSONDecodeError）时返回 []

    提示：
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    """
    # TODO 8：用 try / except 实现
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
            # 或者 return json.loads(path.read_text(encoding="utf-8"))  # 测试读取文件
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    return []


# 损坏的 JSON
tmp_json.write_text("{不是合法 JSON", encoding="utf-8")
check("8.1 损坏 JSON 返回 []", load_json_file(tmp_json), [])

# 正常的 JSON
tmp_json.write_text("[1, 2, 3]", encoding="utf-8")
check("8.2 正常文件读取", load_json_file(tmp_json), [1, 2, 3])

# 文件不存在
check("8.3 文件不存在返回 []", load_json_file(tmp_json.parent / "不存在的文件.json"), [])

# 清理临时文件
if tmp_json.exists():
    tmp_json.unlink()
