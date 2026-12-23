# Day 10：Pydantic + 综合

- **日期**：2026-12-23
- **所属阶段**：第 2 周 · Python 基础 II
- **今日目标**：掌握 Pydantic `BaseModel`、字段校验、导出 JSON；综合复习本周（文件/JSON、异常、类与数据模型、生成器/装饰器、asyncio）
- **验收产出**：命令行「模拟 API 对话」小脚本（含校验）（`python-basics/day10/mini_chat.py`）

---

## 一、今日文件

```
python-basics/day10/
├── pydantic_demo.py     ← 演示代码（看 + 改，运行：uv run day10/pydantic_demo.py）
├── mini_chat.py         ← 今日练习（补全 6 个 TODO，综合脚本）
└── extra_practice.py    ← 加练 8 题（运行：uv run day10/extra_practice.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day10/pydantic_demo.py
uv run day10/mini_chat.py history
uv run day10/mini_chat.py send 你好
uv run day10/mini_chat.py send 今天学 Pydantic
uv run day10/mini_chat.py validate '{"role": "user", "content": "你好"}'
uv run day10/mini_chat.py clear
uv run day10/extra_practice.py
```

> 已在 `pyproject.toml` 中添加依赖 `pydantic`（`uv run` 会自动使用虚拟环境里的版本）。
> `mini_chat.py` 会把会话保存到 `day10/chat_history.json`，属于运行产物，已加入 `.gitignore`。

---

## 二、知识点详解

### 1. 为什么需要 Pydantic

Day 7 学过类型注解：

```python
def add(a: int, b: int) -> int:
    return a + b

add("2", "3")        # "23" ← 运行时不检查类型！注解只是提示
```

**Pydantic 的 `BaseModel` 在创建对象时真正做运行时校验和类型转换**——相当于把 TS 的类型检查搬到了运行时（Python 里的“运行时类型系统”）。

### 2. `BaseModel` 基础与 `ValidationError`

```python
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    name: str
    age: int

u = User(name="张三", age=20)
print(u)                      # name='张三' age=20
print(u.name, u.age)          # 张三 20

# 类型不对 → ValidationError
try:
    User(name="张三", age="abc")
except ValidationError as e:
    err = e.errors()[0]       # 错误列表，每项有 loc（哪个字段）/ msg（原因）/ type
    print(err["loc"][0], err["msg"])
    # age Input should be a valid integer, unable to parse string as an integer

# 缺少必填字段 → ValidationError
User(name="张三")             # age | Field required
```

- 字段由**带类型注解的类属性**定义（和 dataclass 写法一样，但会校验）
- 校验失败抛 `ValidationError`（也是 `ValueError` 的子类，用 `try / except` 捕获）
- `e.errors()` 返回错误明细列表：`loc` 字段路径、`msg` 原因，方便把错误展示给用户或喂回给模型让它重写（D15 会用到）

### 3. 自动类型转换（coercion）

能安全转换的合法值会自动转换：

```python
User(name="张三", age="20").age      # 20（字符串 "20" 转成了 int）
```

`"20"` → `20` 可以安全转换；`"abc"` → 报错。

### 4. `Field`：约束条件与默认值

```python
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    model: str = "mock-model"                              # 默认值
    temperature: float = Field(default=0.7, ge=0, le=2)    # 0 <= temperature <= 2
    max_tokens: int = Field(default=512, gt=0)             # 必须 > 0
    messages: list[str] = Field(min_length=1)              # 至少 1 条消息

ChatRequest(temperature=5, messages=["你好"])   # ValidationError: Input should be less than or equal to 2
```

常用约束：`gt`（大于）、`ge`（大于等于）、`lt`、`le`、`min_length`、`max_length`、`pattern`（正则）、`default`、`default_factory`。

### 5. `Literal`：限制只能取固定几个值

```python
from typing import Literal

class Message(BaseModel):
    role: Literal["system", "user", "assistant"]   # 只能取这三个值
    content: str = Field(min_length=1)             # 不能是空字符串

Message(role="robot", content="hi")
# ValidationError: Input should be 'system', 'user' or 'assistant'
Message(role="user", content="")
# ValidationError: String should have at least 1 character
```

对比 Day 7 `chat.py` 里手写的 `if role not in VALID_ROLES: raise ChatError(...)`——用了 Pydantic 之后，**声明字段就自动带上了校验**。

### 6. 嵌套模型

```python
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
resp.usage.total_tokens      # 15
type(resp.usage).__name__    # "Usage" ← 嵌套 dict 自动解析成模型
```

- `Model.model_validate(dict)`：把 dict 校验并转成模型对象（嵌套的 dict / list 也会递归转成子模型）
- 嵌套字段出错时 `loc` 会给出路径：`('usage', 'completion_tokens')`

### 7. 导出与读取 JSON / dict

| 方法 | 作用 |
|---|---|
| `m.model_dump()` | 模型 → dict |
| `m.model_dump_json()` | 模型 → JSON 字符串（中文不转义） |
| `Message.model_validate(dict)` | dict → 模型（校验） |
| `Message.model_validate_json(text)` | JSON 字符串 → 模型（解析 + 校验一步完成） |

```python
m = Message(role="user", content="你好")
m.model_dump()             # {'role': 'user', 'content': '你好'}
m.model_dump_json()        # {"role":"user","content":"你好"}
Message.model_validate_json('{"role": "user", "content": "你好"}') == m   # True
```

> `model_validate_json` 在 D15「让模型输出稳定 JSON」时是核心工具：模型返回的 JSON 文本直接校验成对象，失败就拿到错误明细去重试。

### 8. `field_validator`：自定义校验

声明式约束不够用时（比如“要去掉空格后再判空”），写自定义校验器（对应 Day 7 dataclass 的 `__post_init__`）：

```python
from pydantic import field_validator

class Profile(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("名字不能为空")
        return v

Profile(name="  张三  ").name     # "张三"
Profile(name="   ")               # ValidationError: Value error, 名字不能为空
```

### 9. dataclass vs Pydantic BaseModel

| 对比 | `@dataclass`（D7） | `BaseModel`（D10） |
|---|---|---|
| 自动生成 `__init__ / __repr__ / __eq__` | ✅ | ✅ |
| 运行时类型校验 | ❌（注解只是提示） | ✅（创建时校验） |
| 类型转换（`"20"` → `20`） | ❌ | ✅ |
| 约束（`Field(ge=0, ...)`） | 需自己写 `__post_init__` | ✅ 声明式 |
| 转 dict / JSON | `asdict()` / 自己 `json.dumps` | `model_dump()` / `model_dump_json()` |
| 适合场景 | 程序内部的纯数据结构 | 来自外部（用户输入 / API 响应 / 模型输出）需要校验的数据 |

### 10. 本周（D6~D10）知识串联

| 天数 | 知识点 | 在今天的 `mini_chat.py` 里用在哪 |
|---|---|---|
| D6 | 文件 / JSON / 异常 / 自定义异常 | `load_history` / `save_history` 读写 `chat_history.json`，`ChatError` |
| D7 | 类、dataclass、会话模型 | `Message` / `ChatResponse` 数据模型（升级成 Pydantic 版） |
| D8 | 装饰器、生成器 | `@timer` 计时装饰器装饰 `mock_api_call` |
| D9 | asyncio | （真实调用模型 API 时用异步客户端，D12 流式输出会用到） |
| D10 | Pydantic 校验 | `Message` / `Usage` / `ChatResponse` 运行时校验 + JSON 互转 |

> 为什么 Agent 开发要学：模型返回的内容（JSON、工具参数、结构化输出）**不可信、可能不合法**，必须用 Pydantic 校验后才能交给下游逻辑；D15 的信息抽取、D16+ 的工具参数解析、全局的 API 响应解析都会反复用到。

---

## 三、演示代码运行结果（pydantic_demo.py）

```
name='张三' age=20
张三 20
字段 age 校验失败：Input should be a valid integer, unable to parse string as an integer
缺少字段： age | Field required
20 int
{'model': 'mock-model', 'temperature': 0.7, 'max_tokens': 512, 'messages': ['你好']}
字段 temperature：Input should be less than or equal to 2
{'role': 'user', 'content': '你好'}
非法角色： Input should be 'system', 'user' or 'assistant'
空内容： String should have at least 1 character
你好！
Usage
15
嵌套字段： ('usage', 'completion_tokens') | Input should be greater than or equal to 0
{'role': 'user', 'content': '你好'}
{"role":"user","content":"你好"}
True
张三
自定义校验： Value error, 名字不能为空
```

---

## 四、今日练习：命令行「模拟 API 对话」（`day10/mini_chat.py`）

一个不联网的模拟聊天 CLI：Pydantic 校验消息与响应、JSON 持久化历史、`@timer` 计时。`mock_api_call` / `main` 已经写好，**需要补全 6 个 TODO**：

1. `Message` 模型：`role: Literal["system", "user", "assistant"]`；`content: str = Field(min_length=1)`
2. `Usage` 模型（`prompt_tokens` / `completion_tokens` / `total_tokens`，都是 `int` + `Field(ge=0)`）和 `ChatResponse` 模型（`reply: str`、`usage: Usage`）
3. `load_history() -> list[Message]`：读 `chat_history.json`；文件不存在返回 `[]`；JSON 损坏打印 `chat_history.json 内容损坏，已按空历史处理` 并返回 `[]`；正常时每条用 `Message.model_validate(item)` 校验
4. `save_history(messages)`：把 `[m.model_dump() for m in messages]` 写入 JSON（`ensure_ascii=False, indent=2`）
5. `send_message(text)`：读历史 → `Message(role="user", content=text)`（空文本会抛 `ValidationError`）→ `mock_api_call([m.model_dump() ...])` → `ChatResponse.model_validate(raw)` → 追加 user 和 assistant 消息 → 保存 → 返回 `response`
6. `print_history(messages)`：空打印 `（暂无消息，用 send 发送一条吧）`；否则编号打印 `"{序号}. [{role}] {content}"`

**预期运行效果**（补全后）：

```
$ uv run day10/mini_chat.py history
（暂无消息，用 send 发送一条吧）
$ uv run day10/mini_chat.py send 你好
[timer] mock_api_call 耗时 0.1003s
助手> 模拟回复：你好
tokens：prompt=2 completion=7 total=9
$ uv run day10/mini_chat.py send 今天学 Pydantic
[timer] mock_api_call 耗时 0.1001s
助手> 模拟回复：今天学 Pydantic
tokens：prompt=21 completion=17 total=38
$ uv run day10/mini_chat.py history
1. [user] 你好
2. [assistant] 模拟回复：你好
3. [user] 今天学 Pydantic
4. [assistant] 模拟回复：今天学 Pydantic
$ uv run day10/mini_chat.py validate '{"role": "robot", "content": "hi"}'
校验失败：
  - role: Input should be 'system', 'user' or 'assistant'
$ uv run day10/mini_chat.py validate '{"role": "user", "content": ""}'
校验失败：
  - content: String should have at least 1 character
$ uv run day10/mini_chat.py validate '{"role": "user", "content": "你好"}'
校验通过：{'role': 'user', 'content': '你好'}
$ uv run day10/mini_chat.py send ""
操作失败：String should have at least 1 character
$ uv run day10/mini_chat.py clear
会话已清空
```

> 每次 `send` 都会打印 `[timer] mock_api_call 耗时 0.10xx s`（耗时数值每次略有不同）。

**加练**（`extra_practice.py`，8 题）：第一个 BaseModel / 类型转换（`"20"` → `20`） / `Field` 约束 / 默认值与 `model_dump` / `Literal` 角色校验 / 嵌套模型 `Order → list[Item]` / JSON 往返（不转义中文） / `field_validator` 去空格与长度校验

---

## 五、验收标准

- [ ] 会用 `BaseModel` 定义带类型注解的数据模型，知道它和 dataclass 的区别
- [ ] 会捕获 `ValidationError` 并读取 `e.errors()` 里的 `loc` / `msg`
- [ ] 会用 `Field` 做约束和默认值，会用 `Literal` 限制固定取值
- [ ] 会定义嵌套模型并用 `model_validate` 从 dict 校验解析
- [ ] 会用 `model_dump` / `model_dump_json` / `model_validate_json` 做 JSON 互转
- [ ] 会用 `@field_validator` 写自定义校验（如去空格、判空）
- [ ] `uv run day10/mini_chat.py` 的 `send / history / clear / validate` 全部跑通，与预期输出一致
- [ ] `uv run day10/extra_practice.py` 全部 `[OK]`

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

---

## 七、明日预告：Day 11 · 第一次调用模型

- 第 3 周开始：LLM 应用入门
- Token、上下文窗口、消息角色、temperature；安装 `openai` SDK、配置 `.env`，发起请求
- 验收产出：脚本输出回复内容和 usage
