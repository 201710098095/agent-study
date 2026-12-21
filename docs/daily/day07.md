# Day 7：类与数据模型

- **日期**：2026-12-18
- **所属阶段**：第 2 周 · Python 基础 II
- **今日目标**：掌握 `class`、`__init__`、`self`、实例属性与方法、继承与 `__str__`、`dataclass` 与类型注解
- **验收产出**：用 dataclass 建模聊天消息 + 会话类（`python-basics/day07/chat.py`）

---

## 一、今日文件

```
python-basics/day07/
├── class_demo.py        ← 演示代码（看 + 改，运行：uv run day07/class_demo.py）
├── chat.py              ← 今日练习（补全 6 个 TODO，运行：uv run day07/chat.py --demo）
└── extra_practice.py    ← 加练 8 题（运行：uv run day07/extra_practice.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day07/class_demo.py
uv run day07/chat.py --demo      # 自动跑一段固定对话，方便验收
uv run day07/chat.py             # 交互式聊天（模拟回复），输入 /exit 退出
uv run day07/extra_practice.py
```

> 今天所有代码都不联网、不写文件，没有运行产物。

---

## 二、知识点详解

### 1. `class`、`__init__`、`self`（对照 JS 的 class / constructor / this）

```python
class Animal:
    def __init__(self, name: str, age: int = 1):   # 构造函数，≈ JS 的 constructor
        self.name = name      # 实例属性：每个实例各自一份
        self.age = age

    def speak(self) -> str:   # 实例方法；第一个参数 self 就是实例自身
        return f"{self.name} 发出声音"

    def __str__(self) -> str: # print(实例) 时自动调用，≈ JS 的 toString
        return f"{self.name}（{self.age} 岁）"

cat = Animal("咪咪", 2)       # 实例化：不写 new
print(cat.name)              # 咪咪
print(cat.speak())           # 咪咪 发出声音
print(cat)                   # 咪咪（2 岁）
```

| JS | Python |
|---|---|
| `constructor(...)` | `__init__(self, ...)` |
| `this.name = name` | `self.name = name` |
| `this` 自动绑定 | `self` 必须作为第一个参数显式写出来，调用时不用传 |
| `new Animal(...)` | 直接 `Animal(...)` |
| `toString()` | `__str__()` |

- 实例属性不用提前声明，在 `__init__` 里 `self.xxx = ...` 赋值即可（而 dataclass / TS 需要声明）
- 方法和普通函数几乎一样，只是第一个参数固定是 `self`
- 类属性（写在 class 里、方法外）被所有实例共享；今天用到的都是实例属性

### 2. 继承、`super()`、方法重写

```python
class Dog(Animal):                        # () 里写父类，≈ class Dog extends Animal
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)       # 先调用父类 __init__，再补自己的属性
        self.breed = breed

    def speak(self) -> str:               # 重写（覆盖）父类同名方法
        return f"{self.name}：汪汪！"

dog = Dog("旺财", 3, "金毛")
dog.speak()                               # "旺财：汪汪！"（用子类的）
str(dog)                                  # "旺财（3 岁）"（子类没写 __str__，用父类的）
isinstance(dog, Dog), isinstance(dog, Animal)   # True True
```

- 子类**不写 `__init__`** 时，自动沿用父类的构造函数
- 子类写了 `__init__`，通常第一行先 `super().__init__(...)` 把父类部分初始化好
- 子类可以重写父类的任何方法，也可调用 `super().speak()` 复用父类实现
- `isinstance(对象, 类)` 判断对象是不是该类（或其子类）的实例

### 3. `__str__` 与 `__repr__`（对象怎么变成字符串）

**先搞清楚这两个是什么**：`__str__` 和 `__repr__` 是 Python 规定好的两个特殊方法名（两边各两个下划线，又叫"魔法方法"）。你不用手动调用，Python 在特定操作时会**自动**去找它们：

- `print(obj)`、`str(obj)`、`f"{obj}"` → 自动调用 `obj.__str__()`
- `repr(obj)`、**以及在列表/字典里打印 `obj`** → 自动调用 `obj.__repr__()`

类比 JS：`__str__` 基本等于 JS 的 `toString()`（`${obj}`、`console.log(obj)` 都会走它）；Python 只是把"转成文字"拆成了两个用途。

**为什么要两个：一个给人看，一个给程序员看**。拿字符串本身举例最直观：

```python
print("你好")        # 你好        ← str：给人看，不带引号
print(repr("你好"))  # '你好'      ← repr：给开发者调试看，带引号，能看出边界
print(["你好"])      # ['你好']    ← 注意：列表里打印元素用的是 repr，所以带引号
```

对象同理：

- `__str__` → **给人看的友好格式**，比如练习里的 `[user] 你好`
- `__repr__` → **给调试看的精确格式**，比如 `Message(role='user', content='你好')`，一眼看出有哪些字段、值是什么

**规则表**（实际运行结果）：

| 类的写法 | `print(obj)` / `str(obj)` / f-string | `repr(obj)` / 打印 `[obj]` |
|---|---|---|
| 两个都没写 | `<__main__.Plain object at 0x00000206...>`（没用的内存地址） | 同上（一样没用） |
| 只写了 `__str__` | 调你写的 `__str__` ✅ | ⚠️ 还是默认的 `<__main__.OnlyStr object at 0x...>` |
| 只写了 `__repr__` | 也调 `__repr__` | 调 `__repr__` ✅ |
| 两个都写 | 用 `__str__` | 用 `__repr__` |

两个容易踩的坑：
1. **只写 `__str__` 时**，`repr()` 和列表里打印不会用它，会退回默认的 `<... object at 0x...>`（地址）
2. **列表/字典打印元素时只认 `__repr__`**，不会用 `__str__`——这就是为什么 `print(["你好"])` 带引号，而 `print(c1.messages)` 输出 `[Message(role='user', content='你好')]` 而不是 `[[user] 你好]`

**对应到今天的演示代码**：

```python
@dataclass
class Message:
    role: str
    content: str

    def __str__(self) -> str:          # 你自己写的（给人看）
        return f"[{self.role}] {self.content}"
```

- `dataclass` **自动生成了 `__repr__`**（输出 `Message(role='user', content='你好')`），但**不自动生成 `__str__`**
- 所以演示里：
  - `print(m1)` → 走你写的 `__str__` → `[user] 你好`
  - `repr(m1)` → 走 dataclass 自动生成的 `__repr__` → `Message(role='user', content='你好')`
  - `print(c1.messages)` → 列表打印元素只认 repr → `[Message(role='user', content='你好')]`

**今天你实际要做什么**：不用写 `__repr__`（dataclass 已经生成了）。`chat.py` 的 TODO 2 只写 `__str__`：

```python
def __str__(self) -> str:
    return f"[{self.role}] {self.content}"
```

因为 `print_history()` 里的 `print(f"{i}. {message}")` 会自动调用它，打印出 `1. [user] 你好`。

> 记住这一句就够了：**`__str__` 给用户看（print 时用），`__repr__` 给开发者调试看（列表里/调试时用）；dataclass 白送 `__repr__`，`__str__` 自己写。**

### 4. 类型注解（≈ TS 的类型，但只是提示）

```python
count: int = 0
names: list[str] = ["Alice", "Bob"]
maybe: str | None = None            # 可能是 str 也可能是 None（≈ TS 的 string | null）

def add(a: int, b: int) -> int:
    return a + b

add.__annotations__                 # {'a': int, 'b': int, 'return': int}
```

- 常用写法：`list[str]`、`dict[str, int]`、`str | None`、`int | float`
- **Python 运行时不检查类型**！`add("2", "3")` 不会报错，会拼接成 `"23"`（与 TS 编译期报错不同）
- 作用：IDE 补全、类型提示、团队协作可读性；后面写函数签名时顺手加上
- 真正的运行时校验要等 D10 学 Pydantic（`BaseModel`）

### 5. `dataclass`：数据类的偷懒写法

```python
from dataclasses import dataclass, field

@dataclass
class Message:
    role: str
    content: str

    def __str__(self) -> str:          # 仍可自定义方法
        return f"[{self.role}] {self.content}"
```

在类上写 `@dataclass`，只声明**带类型注解的字段**，Python 自动帮你生成：

- `__init__`：`Message("user", "你好")` 或 `Message(role="user", content="你好")` 都行
- `__repr__`：`Message(role='user', content='你好')`
- `__eq__`：按字段逐一比较，`Message("user", "你好") == Message("user", "你好")` 为 `True`
  （普通类默认比的是对象地址，为 `False`）

**默认值**：

```python
@dataclass
class Conversation:
    title: str
    messages: list[Message] = field(default_factory=list)   # 列表/字典用 default_factory
    archived: bool = False                                   # 不可变默认值直接写
```

- 列表、字典这类可变默认值要用 `field(default_factory=list)`：每个实例各自新建一份空列表
- 若直接写 `messages: list[Message] = []` 会让所有实例共享同一个列表（经典坑）

**`__post_init__`：创建后校验**：

```python
@dataclass
class Score:
    value: int

    def __post_init__(self):           # __init__ 执行完自动调用
        if not 0 <= self.value <= 100:
            raise ValueError(f"分数 {self.value} 超出范围 0~100")

Score(120)                             # raise ValueError
```

**`frozen=True`：创建后不可修改**（只读数据）：

```python
@dataclass(frozen=True)
class Point:
    x: int
    y: int

p = Point(1, 2)
p.x = 10        # raise FrozenInstanceError
```

**`asdict()`：转成 dict**（方便写 JSON 或发给 API）：

```python
from dataclasses import asdict
asdict(Message("user", "你好"))        # {'role': 'user', 'content': '你好'}
```

### 6. 为什么 Agent 开发要学这个

- 聊天机器人和 Agent 的核心数据结构就是**消息**：`{"role": "user" / "assistant" / "system" / "tool", "content": ...}` —— 用 dataclass 建模 `Message` 是第 3 周调模型 API 的准备
- 一个会话 = `list[Message]` 按顺序追加，历史管理、截断、清空都封装在会话类里
- 类型注解 + 数据模型 + 校验，就是后面 Pydantic（D10）、LangGraph 状态（D34）的思想基础

---

## 三、演示代码运行结果（class_demo.py）

```
咪咪 2
咪咪 发出声音
咪咪（2 岁）
旺财（3 岁）
旺财：汪汪！
金毛
True True
0 ['Alice', 'Bob'] None
5
{'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
23
False
[user] 你好
Message(role='user', content='你好')
True
{'role': 'user', 'content': '你好'}
[Message(role='user', content='你好')]
[]
Score(value=90)
创建失败：分数 120 超出范围 0~100
Point(x=1, y=2)
frozen 实例的属性不能修改
```

---

## 四、今日练习：聊天消息模型 + 会话类（`day07/chat.py`）

用 `@dataclass` 建模 `Message` + `Conversation` 会话类，`main` 交互循环和 `--demo` 脚本已经写好，**需要补全 6 个 TODO**：

1. `Message.to_dict()`：返回 `{"role": self.role, "content": self.content}`
2. `Message.__str__()`：返回 `[角色] 内容`（例：`[user] 你好`）
3. `Conversation.add_message(role, content)`：
   - `role` 不在 `VALID_ROLES` → `raise ChatError(f"非法角色：{role}（只支持 {' / '.join(VALID_ROLES)}）")`
   - 创建 `Message(role, content)` 追加到 `self.messages` 并返回它
4. `Conversation.to_api_messages()`：返回 `list[dict]`；若 `self.system_prompt` 非空，最前面放 `{"role": "system", "content": self.system_prompt}`，后面依次是每条消息的 `to_dict()`
5. `Conversation.print_history()`：空列表打印 `（暂无消息）`；否则从 1 开始编号逐条打印 `"{序号}. {消息}"`（例：`1. [user] 你好`）
6. `Conversation.stats()`：返回 `{"total": 总条数, "user": user 条数, "assistant": assistant 条数}`
   （提示：`sum(1 for m in self.messages if m.role == "user")`）

**预期运行效果**（补全后）：

```
$ uv run day07/chat.py --demo
── 会话历史 ──
1. [user] 你好，我是前端开发
2. [assistant] 收到：你好，我是前端开发（这是模拟回复，第 3 周会换成真实模型）
3. [user] 今天学 dataclass
4. [assistant] 收到：今天学 dataclass（这是模拟回复，第 3 周会换成真实模型）
── 统计 ──
{'total': 4, 'user': 2, 'assistant': 2}
── 发给模型 API 的 messages ──
{'role': 'system', 'content': '你是一个友好的学习助手'}
{'role': 'user', 'content': '你好，我是前端开发'}
{'role': 'assistant', 'content': '收到：你好，我是前端开发（这是模拟回复，第 3 周会换成真实模型）'}
{'role': 'user', 'content': '今天学 dataclass'}
{'role': 'assistant', 'content': '收到：今天学 dataclass（这是模拟回复，第 3 周会换成真实模型）'}
── 非法角色校验 ──
操作失败：非法角色：robot（只支持 system / user / assistant）
```

交互式运行（`uv run day07/chat.py`）：

```
$ uv run day07/chat.py
简易聊天（模拟回复）。命令：/history 历史，/stats 统计，/clear 清空，/exit 退出
你> 你好
助手> 收到：你好（这是模拟回复，第 3 周会换成真实模型）
你> /history
1. [user] 你好
2. [assistant] 收到：你好（这是模拟回复，第 3 周会换成真实模型）
你> /stats
{'total': 2, 'user': 1, 'assistant': 1}
你> /clear
会话已清空
你> /history
（暂无消息）
你> /exit
```

**加练**（`extra_practice.py`，8 题）：定义类 `Point` / `__str__` / 继承 `Cat(Animal)` + `super()` / 类型注解 / dataclass 字段默认值 / `field(default_factory=list)` / `__post_init__` 校验 / `Course` 综合（dataclass + 去重方法）

**完成情况**（✅ 2026-12-21 验收通过）：
- [x] TODO 1~6 补全，`chat.py --demo` 输出与预期完全一致
- [x] 非法角色 `robot` 被 `ChatError` 拦截：`操作失败：非法角色：robot（只支持 system / user / assistant）`
- [x] 边界验证通过：`system_prompt=None` 时不插 system 消息；`clear()` 清空消息但保留 `system_prompt`；`add_message` 返回 `Message` 实例；清空后 `stats()` 全为 0
- [x] 加练 1~8 题全部 `[OK]`（22/22）

完成后的核心代码：

`chat.py`：
```python
@dataclass
class Message:
    role: str
    content: str

    def to_dict(self) -> dict:
        return {"role": self.role, "content": self.content}

    def __str__(self) -> str:
        return f"[{self.role}] {self.content}"


class Conversation:
    ...
    def add_message(self, role: str, content: str) -> Message:
        if role not in VALID_ROLES:
            raise ChatError(f"非法角色：{role}（只支持 {' / '.join(VALID_ROLES)}）")
        message = Message(role, content)
        self.messages.append(message)
        return message

    def to_api_messages(self) -> list[dict]:
        api_messages = []
        if self.system_prompt:
            api_messages.append({"role": "system", "content": self.system_prompt})
        api_messages.extend([msg.to_dict() for msg in self.messages])
        return api_messages

    def print_history(self) -> None:
        if not self.messages:
            print("（暂无消息）")
        else:
            for i, msg in enumerate(self.messages, start=1):
                print(f"{i}. {msg}")

    def stats(self) -> dict:
        return {
            "total": len(self.messages),
            "user": sum(1 for m in self.messages if m.role == "user"),
            "assistant": sum(1 for m in self.messages if m.role == "assistant")
        }
```

`extra_practice.py` 题 8：
```python
@dataclass
class Course:
    name: str
    students: list[str] = field(default_factory=list)

    def enroll(self, student: str) -> None:
        if student not in self.students:
            self.students.append(student)

    def count(self) -> int:
        return len(self.students)
```

验证结果：
```
$ uv run day07/chat.py --demo
── 会话历史 ──
1. [user] 你好，我是前端开发
2. [assistant] 收到：你好，我是前端开发（这是模拟回复，第 3 周会换成真实模型）
3. [user] 今天学 dataclass
4. [assistant] 收到：今天学 dataclass（这是模拟回复，第 3 周会换成真实模型）
── 统计 ──
{'total': 4, 'user': 2, 'assistant': 2}
── 发给模型 API 的 messages ──
{'role': 'system', 'content': '你是一个友好的学习助手'}
{'role': 'user', 'content': '你好，我是前端开发'}
{'role': 'assistant', 'content': '收到：你好，我是前端开发（这是模拟回复，第 3 周会换成真实模型）'}
{'role': 'user', 'content': '今天学 dataclass'}
{'role': 'assistant', 'content': '收到：今天学 dataclass（这是模拟回复，第 3 周会换成真实模型）'}
── 非法角色校验 ──
操作失败：非法角色：robot（只支持 system / user / assistant）

$ uv run day07/extra_practice.py → 22/22 [OK]
边界测试（system_prompt=None / clear 保留 system / add_message 返回值）→ OK
```

验收点评：
- 6 个 TODO 全部正确：`add_message` 按「校验角色 → 创建 Message → 追加 → 返回」顺序，越界由 `ChatError` 拦截；`to_api_messages` 用 `if self.system_prompt` 同时处理了 `None` 和空字符串，且 system 消息置顶；`stats` 用了提示里的生成器表达式 `sum(1 for ...)`，正确统计三种计数
- 加练 22/22 全对：`Cat.__init__` 用 `super().__init__(name)` 初始化父类部分；`User.__post_init__` 用 `if not self.name` 同时拦截空字符串；`Course.enroll` 用 `student not in self.students` 去重，简洁
- 小清理：`chat.py` 顶部 `from dataclasses import dataclass, field` 里的 `field` 没用到，可以改成 `from dataclasses import dataclass`（不影响运行）

---

## 五、验收标准

- [x] 会写 `class`、`__init__(self, ...)`、实例属性和实例方法，能说出 `self` 是什么
- [x] 会写继承（`class 子类(父类)` + `super().__init__`）和方法重写，会用 `isinstance`
- [x] 会写 `__str__`，知道 `dataclass` 自动生成了 `__init__ / __repr__ / __eq__`
- [x] 会给变量和函数加类型注解，知道 Python 运行时不强制检查类型
- [x] 知道列表字段要用 `field(default_factory=list)`，知道 `__post_init__` 和 `frozen=True` 的作用
- [x] `uv run day07/chat.py --demo` 与预期输出一致，`add_message("robot", ...)` 被 `ChatError` 拦截
- [x] `uv run day07/extra_practice.py` 全部 `[OK]`

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

- **`__str__` 和 `__repr__` 到底干嘛的？** 两个都是"对象转字符串"的自动调用方法（双下划线魔法方法，不用手动调）：`print(obj)` / `str(obj)` / f-string 走 `__str__`（给人看，友好格式）；`repr(obj)` / 在列表字典里打印元素走 `__repr__`（给开发者调试看，精确格式）。只写 `__str__` 时，`repr()` 和列表里打印还是默认的 `<... object at 0x...>`；`dataclass` 自动生成 `__repr__`、不生成 `__str__`。所以 `print(m1)` 输出 `[user] 你好`（自定义 `__str__`），`repr(m1)` 输出 `Message(role='user', content='你好')`（dataclass 自动生成），`print(c1.messages)` 输出 `[Message(role='user', content='你好')]`（列表元素只认 repr）。详见上文知识点 3

---

## 七、明日预告：Day 8 · 进阶特性

- 生成器 / `yield`
- 装饰器（类比高阶函数 / HOC）
- 上下文管理器
- 验收产出：写一个计时装饰器 + 分页生成器
