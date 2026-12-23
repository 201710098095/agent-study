"""
Day 10 加练：Pydantic 数据校验（共 8 题）

运行方式（在 python-basics 目录下）：
    uv run day10/extra_practice.py

把每个 TODO 补全，再运行查看 [OK] / [X]。
卡住就看每题下面的「提示」，或者翻 pydantic_demo.py 对应段落。
"""

from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


def raises_validation_error(fn):
    """执行 fn()：抛出 ValidationError 返回 True，否则返回 False"""
    try:
        fn()
        return False
    except ValidationError:
        return True


# ══════════════ 题 1（热身）：第一个 BaseModel ══════════════
print("── 题 1：User 模型 ──")


class User(BaseModel):
    # TODO 1：加上 name: str 和 age: int 两个字段
    pass


u = User(name="张三", age=20)
check("1.1 name 字段", getattr(u, "name", None), "张三")
check("1.2 age 字段", getattr(u, "age", None), 20)
check("1.3 缺字段抛 ValidationError", raises_validation_error(lambda: User(name="张三")), True)


# ══════════════ 题 2（热身）：类型转换 ══════════════
print("── 题 2：类型转换 ──")

u2 = User(name="李四", age="20")
check("2.1 字符串数字转 int", getattr(u2, "age", None), 20)
check("2.2 类型是 int", type(getattr(u2, "age", None)).__name__, "int")


# ══════════════ 题 3（基础）：Field 约束 ══════════════
print("── 题 3：Field 约束 ──")


class Product(BaseModel):
    # TODO 3：name: str = Field(min_length=1)；price: float = Field(gt=0)
    pass


p = Product(name="书", price=12.5)
check("3.1 正常创建", getattr(p, "price", None), 12.5)
check("3.2 price=0 抛 ValidationError", raises_validation_error(lambda: Product(name="书", price=0)), True)
check("3.3 空 name 抛 ValidationError", raises_validation_error(lambda: Product(name="", price=1)), True)


# ══════════════ 题 4（基础）：默认值与 model_dump ══════════════
print("── 题 4：默认值与 model_dump ──")


class Todo(BaseModel):
    # TODO 4：text: str；done: bool = False
    pass


t = Todo(text="学习 Pydantic")
check("4.1 默认 done=False", getattr(t, "done", None), False)
check(
    "4.2 model_dump 转 dict",
    t.model_dump() if hasattr(t, "model_dump") else None,
    {"text": "学习 Pydantic", "done": False},
)


# ══════════════ 题 5（中等）：Literal 限制取值 ══════════════
print("── 题 5：Literal 限制取值 ──")


class ChatMessage(BaseModel):
    # TODO 5：role: Literal["system", "user", "assistant"]；content: str = Field(min_length=1)
    pass


m = ChatMessage(role="user", content="你好")
check("5.1 合法角色", getattr(m, "role", None), "user")
check("5.2 非法角色抛 ValidationError", raises_validation_error(lambda: ChatMessage(role="robot", content="hi")), True)
check("5.3 空内容抛 ValidationError", raises_validation_error(lambda: ChatMessage(role="user", content="")), True)


# ══════════════ 题 6（中等）：嵌套模型 ══════════════
print("── 题 6：嵌套模型 ──")


class Item(BaseModel):
    # TODO 6：name: str；price: float = Field(gt=0)
    pass


class Order(BaseModel):
    # TODO 6：customer: str；items: list[Item]
    pass


o = Order(customer="张三", items=[{"name": "书", "price": 12.5}])
items = getattr(o, "items", None)
first_item = items[0] if items else None
check("6.1 嵌套 dict 自动变成 Item", type(first_item).__name__ if first_item is not None else None, "Item")
check("6.2 嵌套字段值", getattr(first_item, "price", None) if first_item is not None else None, 12.5)
check(
    "6.3 嵌套字段校验失败",
    raises_validation_error(lambda: Order(customer="张三", items=[{"name": "书", "price": 0}])),
    True,
)
check(
    "6.4 model_dump",
    o.model_dump() if hasattr(o, "model_dump") else None,
    {"customer": "张三", "items": [{"name": "书", "price": 12.5}]},
)


# ══════════════ 题 7（中等）：JSON 导出与读回 ══════════════
print("── 题 7：JSON 往返 ──")


class Note(BaseModel):
    # TODO 7：title: str；tags: list[str] = Field(default_factory=list)
    pass


note = Note(title="学习笔记", tags=["Python", "Pydantic"])
text = note.model_dump_json() if hasattr(note, "model_dump_json") else ""
check("7.1 导出 JSON 字符串（含内容且中文不转义）", "学习笔记" in text and "\\u" not in text, True)
restored = Note.model_validate_json(text) if text else None
check("7.2 读回后 title 正确", getattr(restored, "title", None) if restored is not None else None, "学习笔记")
check("7.3 读回后 tags 正确", getattr(restored, "tags", None) if restored is not None else None, ["Python", "Pydantic"])


# ══════════════ 题 8（挑战）：field_validator 自定义校验 ══════════════
print("── 题 8：field_validator ──")


class Account(BaseModel):
    username: str

    # TODO 8：用 @field_validator("username") + @classmethod 校验：
    #   1) 去掉首尾空格 v = v.strip()
    #   2) 为空 → raise ValueError("用户名不能为空")
    #   3) 长度 < 3 → raise ValueError("用户名至少 3 个字符")
    #   4) return v
    @field_validator("username")
    @classmethod
    def check_username(cls, v: str) -> str:
        return v


check("8.1 正常用户名", getattr(Account(username="alice"), "username", None), "alice")
check("8.2 自动去掉首尾空格", getattr(Account(username="  bob  "), "username", None), "bob")
check("8.3 空用户名抛 ValidationError", raises_validation_error(lambda: Account(username="   ")), True)
check("8.4 太短抛 ValidationError", raises_validation_error(lambda: Account(username="ab")), True)
