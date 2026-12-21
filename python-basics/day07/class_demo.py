"""
Day 7 演示：类、继承、类型注解与 dataclass

运行方式（在 python-basics 目录下）：
    uv run day07/class_demo.py
"""

from dataclasses import FrozenInstanceError, asdict, dataclass, field


# ───────────── 1. class、__init__、self、实例方法 ─────────────
class Animal:
    """动物类：__init__ 是构造函数（≈ JS 的 constructor）"""

    def __init__(self, name: str, age: int = 1):
        self.name = name      # 实例属性：每个实例各自保存一份
        self.age = age

    def speak(self) -> str:
        # 实例方法：第一个参数 self 是实例自身（≈ JS 的 this，但必须显式写出来）
        return f"{self.name} 发出声音"

    def __str__(self) -> str:
        # print(实例) 时自动调用（≈ JS 的 toString）
        return f"{self.name}（{self.age} 岁）"


cat = Animal("咪咪", 2)
print(cat.name, cat.age)      # 咪咪 2
print(cat.speak())            # 咪咪 发出声音
print(cat)                    # 咪咪（2 岁）


# ───────────── 2. 继承、super()、方法重写 ─────────────
class Dog(Animal):                # () 里写父类（≈ JS 的 class Dog extends Animal）
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)   # 先调用父类 __init__，再补充自己的属性
        self.breed = breed

    def speak(self) -> str:           # 重写（覆盖）父类同名方法
        return f"{self.name}：汪汪！"


dog = Dog("旺财", 3, "金毛")
print(dog)                       # 旺财（3 岁） ← 继承自父类的 __str__
print(dog.speak())               # 旺财：汪汪！
print(dog.breed)                 # 金毛
print(isinstance(dog, Dog), isinstance(dog, Animal))   # True True ← 子类实例也是父类实例


# ───────────── 3. 类型注解：提示给人和 IDE 看，运行时不强制检查 ─────────────
# 变量注解（≈ TS 的 : type）
count: int = 0
names: list[str] = ["Alice", "Bob"]
maybe: str | None = None          # 可能是 str 也可能是 None（≈ TS 的 string | null）
print(count, names, maybe)       # 0 ['Alice', 'Bob'] None


# 函数注解：参数类型 + 返回类型
def add(a: int, b: int) -> int:
    return a + b


print(add(2, 3))                 # 5
print(add.__annotations__)       # {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
# 注意：Python 运行时不检查类型（不像 TS 编译期直接报错），注解只是提示
print(add("2", "3"))             # 23 ← 没报错，字符串拼接了；运行时校验交给 Pydantic（D10）


# ───────────── 4. dataclass：自动生成 __init__ / __repr__ / __eq__ ─────────────
# 先看普通类：字段少也要手写 __init__，而且比较默认比的是「对象地址」
class PlainMessage:
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content


print(PlainMessage("user", "你好") == PlainMessage("user", "你好"))   # False ← 两个不同对象


@dataclass
class Message:
    """用 @dataclass 装饰：写字段声明即可，其余样板代码自动生成"""
    role: str
    content: str

    def __str__(self) -> str:          # dataclass 里照样可以自定义方法
        return f"[{self.role}] {self.content}"


m1 = Message("user", "你好")
m2 = Message(role="user", content="你好")
print(m1)                            # [user] 你好 ← 走了自定义的 __str__
print(repr(m1))                      # Message(role='user', content='你好') ← 自动生成的 __repr__
print(m1 == m2)                      # True ← 自动按字段逐个比较（普通类是 False）
print(asdict(m1))                    # {'role': 'user', 'content': '你好'} ← 转 dict，方便存 JSON


# ───────────── 5. 默认值与 field(default_factory=...)：列表字段不要被共享 ─────────────
@dataclass
class Conversation:
    title: str
    messages: list[Message] = field(default_factory=list)   # 空列表要这样写，每个实例各自新建一份
    archived: bool = False                                   # 不可变默认值直接写


c1 = Conversation("会话 A")
c2 = Conversation("会话 B")
c1.messages.append(Message("user", "你好"))
print(c1.messages)        # [Message(role='user', content='你好')]
print(c2.messages)        # [] ← c1 和 c2 的列表互不影响


# ───────────── 6. __post_init__：创建后自动校验字段 ─────────────
@dataclass
class Score:
    value: int

    def __post_init__(self):          # __init__ 执行完之后自动调用
        if not 0 <= self.value <= 100:
            raise ValueError(f"分数 {self.value} 超出范围 0~100")


print(Score(90))                      # Score(value=90)
try:
    Score(120)
except ValueError as e:
    print(f"创建失败：{e}")           # 创建失败：分数 120 超出范围 0~100


# ───────────── 7. frozen=True：创建后不可修改（只读数据） ─────────────
@dataclass(frozen=True)
class Point:
    x: int
    y: int


p = Point(1, 2)
print(p)                              # Point(x=1, y=2)
try:
    p.x = 10
except FrozenInstanceError:
    print("frozen 实例的属性不能修改")
