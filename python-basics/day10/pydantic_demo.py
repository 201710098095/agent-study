"""
Day 10 演示：Pydantic 数据校验 + 本周综合

运行方式（在 python-basics 目录下）：
    uv run day10/pydantic_demo.py
"""

from typing import Literal

from pydantic import BaseModel, Field, ValidationError, field_validator


# ───────────── 1. BaseModel：运行时真正做校验的数据模型 ─────────────
# Day 7 的类型注解只是给 IDE / 人看的提示，运行时并不检查；
# Pydantic 的 BaseModel 在「创建对象时」按类型注解真正校验和转换
class User(BaseModel):
    name: str
    age: int


u = User(name="张三", age=20)
print(u)                          # name='张三' age=20
print(u.name, u.age)              # 张三 20

# 类型不对 → ValidationError（和 Day 6 一样用 try / except 捕获）
try:
    User(name="张三", age="abc")
except ValidationError as e:
    err = e.errors()[0]           # errors() 返回错误列表，每项有 loc / msg / type
    print(f"字段 {err['loc'][0]} 校验失败：{err['msg']}")

# 缺少必填字段 → ValidationError
try:
    User(name="张三")
except ValidationError as e:
    err = e.errors()[0]
    print("缺少字段：", err["loc"][0], "|", err["msg"])


# ───────────── 2. 自动类型转换（coercion） ─────────────
# 能安全转换的合法字符串会自动转成目标类型
age = User(name="张三", age="20").age
print(age, type(age).__name__)          # 20 int ← 字符串 "20" 自动转成了 int


# ───────────── 3. Field：约束条件与默认值 ─────────────
class ChatRequest(BaseModel):
    model: str = "mock-model"                              # 默认值
    temperature: float = Field(default=0.7, ge=0, le=2)    # 0 <= temperature <= 2
    max_tokens: int = Field(default=512, gt=0)             # 必须 > 0
    messages: list[str] = Field(min_length=1)              # 至少 1 条消息


req = ChatRequest(messages=["你好"])
print(req.model_dump())
# {'model': 'mock-model', 'temperature': 0.7, 'max_tokens': 512, 'messages': ['你好']}

try:
    ChatRequest(temperature=5, messages=["你好"])
except ValidationError as e:
    err = e.errors()[0]
    print(f"字段 {err['loc'][0]}：{err['msg']}")


# ───────────── 4. Literal：限制只能取固定几个值 ─────────────
# Day 7 的 chat.py 手写了 VALID_ROLES 校验；Pydantic 用 Literal 直接把非法值拦在模型外
class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1)


print(Message(role="user", content="你好").model_dump())   # {'role': 'user', 'content': '你好'}

try:
    Message(role="robot", content="你好")
except ValidationError as e:
    print("非法角色：", e.errors()[0]["msg"])

try:
    Message(role="user", content="")
except ValidationError as e:
    print("空内容：", e.errors()[0]["msg"])


# ───────────── 5. 嵌套模型：从 dict 自动解析成模型 ─────────────
class Usage(BaseModel):
    prompt_tokens: int = Field(ge=0)
    completion_tokens: int = Field(ge=0)
    total_tokens: int = Field(ge=0)


class ChatResponse(BaseModel):
    reply: str
    usage: Usage


resp = ChatResponse.model_validate({
    "reply": "你好！",
    "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
})
print(resp.reply)                    # 你好！
print(type(resp.usage).__name__)     # Usage ← 嵌套的 dict 自动变成了 Usage 模型
print(resp.usage.total_tokens)       # 15

# 嵌套字段校验失败时，loc 会指出具体路径
try:
    ChatResponse.model_validate({
        "reply": "你好！",
        "usage": {"prompt_tokens": 10, "completion_tokens": -1, "total_tokens": 15},
    })
except ValidationError as e:
    err = e.errors()[0]
    print("嵌套字段：", err["loc"], "|", err["msg"])


# ───────────── 6. 导出与读取 JSON / dict ─────────────
m = Message(role="user", content="你好")
print(m.model_dump())        # {'role': 'user', 'content': '你好'}   → dict
print(m.model_dump_json())   # {"role":"user","content":"你好"}      → JSON 字符串（中文不转义）

# JSON 字符串 → 模型（解析 + 校验一步完成；Day 15 让模型输出稳定 JSON 时会反复用）
from_json = Message.model_validate_json('{"role": "user", "content": "你好"}')
print(from_json == m)        # True


# ───────────── 7. field_validator：自定义校验逻辑 ─────────────
# 对应 Day 7 dataclass 的 __post_init__：声明式约束不够用时，自己写校验
class Profile(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("名字不能为空")
        return v


print(Profile(name="  张三  ").name)     # 张三（自动去掉了首尾空格）

try:
    Profile(name="   ")
except ValidationError as e:
    print("自定义校验：", e.errors()[0]["msg"])


# ───────────── 小结 ─────────────
# dataclass：适合纯数据结构，自动生成 __init__ / __repr__ / __eq__，不做运行时校验
# Pydantic BaseModel：dataclass 的功能 + 运行时校验 + 类型转换 + JSON 互转
# 适合「来自外部（用户输入 / API 响应 / 模型输出）需要校验」的数据
