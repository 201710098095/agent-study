"""
Day 6 练习：命令行待办工具（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day06/todo.py list
    uv run day06/todo.py add 学习 Python
    uv run day06/todo.py done 1
    uv run day06/todo.py remove 2

数据持久化到同目录下的 todos.json（JSON 数组）：
    [
      {"text": "学习 Python", "done": false}
    ]

任务：补全 6 个 TODO（读文件 / 写文件 / 增删改查），main() 已经写好不用改。
补全前运行不会崩溃，但命令没有实际效果。
"""

import json
import sys
from pathlib import Path

# 数据文件固定放在本脚本同级目录（不依赖你在哪个目录运行命令）
DATA_FILE = Path(__file__).resolve().parent / "todos.json"


class TodoError(Exception):
    """自定义异常：序号越界等业务错误时抛出"""


# ══════════════ TODO 1：读取待办列表 ══════════════
def load_todos():
    """
    读取 DATA_FILE，返回待办列表（list[dict]）
    文件不存在时返回 []
    JSON 内容损坏（json.JSONDecodeError）时打印提示并返回 []
    """
    # TODO 1：实现读取逻辑
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("todos.json 内容损坏，已按空列表处理")
        return []
    return []


# ══════════════ TODO 2：保存待办列表 ══════════════
def save_todos(todos):
    """
    把 todos 列表写入 DATA_FILE（JSON 格式）
    要求：中文不转义（ensure_ascii=False）、缩进 2 格（indent=2）
    """
    # TODO 2：实现写入逻辑
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)
    pass


# ══════════════ TODO 3：添加待办 ══════════════
def add_todo(text):
    """
    新增一条待办 {"text": text, "done": False} 并保存，打印 "已添加：{text}"
    """
    # TODO 3：实现添加逻辑
    todos = load_todos()
    todos.append({"text": text, "done": False})
    save_todos(todos)
    print(f"已添加：{text}")
    pass


# ══════════════ TODO 4：打印待办列表 ══════════════
def list_todos():
    """
    读取并打印所有待办：
      空列表 → 打印 "待办列表为空，用 add 添加一条吧"
      有数据 → 每行一条，格式："{序号}. [{标记}] {内容}"
               已完成为 "x"，未完成为空格 " "
    例：
      1. [ ] 学习 Python
      2. [x] 写 Day6 练习
    """
    # TODO 4：实现列表打印逻辑
    todos = load_todos()
    if not todos: 
        print("待办列表为空，用 add 添加一条吧")
    else:
        for i, todo in enumerate(todos, start=1):
            mark = "x" if todo["done"] else " "
            print(f"{i}. [{mark}] {todo['text']}")
    pass


# ══════════════ TODO 5：标记完成 ══════════════
def mark_done(index):
    """
    把第 index 条（从 1 开始数）标记为已完成并保存，打印 "已完成：{text}"
    如果 index 越界（小于 1 或大于列表长度），抛出：
        raise TodoError(f"序号 {index} 不存在（当前共 {len(todos)} 条）")
    """
    # TODO 5：实现标记完成逻辑
    todos = load_todos()
    if index < 1 or index > len(todos):
        raise TodoError(f"序号 {index} 不存在（当前共 {len(todos)} 条）")
    todos[index - 1]["done"] = True
    save_todos(todos)
    print(f"已完成：{todos[index - 1]['text']}")
    pass


# ══════════════ TODO 6：删除待办 ══════════════
def remove_todo(index):
    """
    删除第 index 条（从 1 开始数）并保存，打印 "已删除：{text}"
    如果 index 越界，抛出的错误信息与 mark_done 相同：
        raise TodoError(f"序号 {index} 不存在（当前共 {len(todos)} 条）")
    提示：先取出 todo = todos[index - 1]，再用 todos.pop(index - 1) 删除
    """
    # TODO 6：实现删除逻辑
    todos = load_todos()
    if index < 1 or index > len(todos):
        raise TodoError(f"序号 {index} 不存在（当前共 {len(todos)} 条）")
    todo = todos.pop(index - 1)
    save_todos(todos)
    print(f"已删除：{todo['text']}")
    pass


# ───────────── 命令解析（已写好，不用改） ─────────────
def main():
    args = sys.argv[1:]
    if not args or args[0] == "list":
        list_todos()
    elif args[0] == "add":
        if len(args) < 2:
            print("用法：uv run day06/todo.py add <内容>")
            return
        add_todo(" ".join(args[1:]))
    elif args[0] in ("done", "remove"):
        if len(args) < 2:
            print(f"用法：uv run day06/todo.py {args[0]} <序号>")
            return
        try:
            index = int(args[1])
            if args[0] == "done":
                mark_done(index)
            else:
                remove_todo(index)
        except ValueError:
            print("序号必须是数字")
        except TodoError as e:
            print(f"操作失败：{e}")
    else:
        print("未知命令。支持：list / add <内容> / done <序号> / remove <序号>")


if __name__ == "__main__":
    main()
