"""
Day 7 加练：类、继承、类型注解与 dataclass（共 8 题）

运行方式（在 python-basics 目录下）：
    uv run day07/extra_practice.py

把每个 TODO 补全，再运行查看 [OK] / [X]。
卡住就看每题下面的「提示」，或者翻 class_demo.py 对应段落。
"""

from dataclasses import dataclass, field


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 题 1（热身）：类、__init__、实例方法 ══════════════
print("── 题 1：定义类 ──")


class Point:
    """
    平面上的点：
      __init__(self, x, y) 保存 self.x、self.y
      distance_to_origin() 返回 (self.x ** 2 + self.y ** 2) ** 0.5
    """

    def __init__(self, x, y):
        # TODO 1：保存 self.x 和 self.y
        self.x = x
        self.y = y

    def distance_to_origin(self):
        # TODO 1：返回到原点的距离（提示：(self.x ** 2 + self.y ** 2) ** 0.5）
        return (self.x ** 2 + self.y ** 2) ** 0.5


p = Point(3, 4)
check("1.1 x 属性", p.x, 3)
check("1.2 到原点距离", p.distance_to_origin(), 5.0)


# ══════════════ 题 2（热身）：__str__ 打印格式 ══════════════
print("── 题 2：__str__ ──")


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        # TODO 2：返回 f"《{self.title}》- {self.author}"
        return f"《{self.title}》- {self.author}"


check("2.1 __str__", str(Book("Python 入门", "张三")), "《Python 入门》- 张三")


# ══════════════ 题 3（基础）：继承 + super() ══════════════
print("── 题 3：继承 ──")


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Cat(Animal):
    def __init__(self, name, color):
        # TODO 3：先调用 super().__init__(name) 保存 name，再保存 self.color = color
        super().__init__(name)
        self.color = color

    def speak(self):
        # TODO 3：返回 f"{self.name}：喵~"
        return f"{self.name}：喵~"


cat = Cat("咪咪", "橘色")
check("3.1 继承的 name 属性", cat.name, "咪咪")
check("3.2 自己的 color 属性", cat.color, "橘色")
check("3.3 重写 speak", cat.speak(), "咪咪：喵~")
check("3.4 isinstance 检查", isinstance(cat, Animal), True)


# ══════════════ 题 4（基础）：类型注解 ══════════════
print("── 题 4：类型注解 ──")


# TODO 4：给函数加上类型注解：price: float、discount: float，返回类型 -> float
def final_price(price: float, discount: float) -> float:
    return round(price * (1 - discount), 2)


check("4.1 函数结果", final_price(100, 0.2), 80.0)
annotations = final_price.__annotations__
check("4.2 参数 price 注解", annotations.get("price"), float)
check("4.3 参数 discount 注解", annotations.get("discount"), float)
check("4.4 返回值注解", annotations.get("return"), float)


# ══════════════ 题 5（中等）：dataclass 基本用法 ══════════════
print("── 题 5：dataclass 字段 ──")


@dataclass
class Task:
    """TODO 5：补全两个字段：title: str、done: bool = False"""

    title: str
    done: bool = False


try:
    t1 = Task("写代码")
    t2 = Task("写代码")
    t3 = Task("写代码", True)
    check("5.1 默认 done=False", t1.done, False)
    check("5.2 自动按字段比较相等", t1 == t2, True)
    check("5.3 指定 done=True", t3.done, True)
except TypeError:
    check("5.1 默认 done=False", "未完成（Task 还不能接收参数）", False)
    check("5.2 自动按字段比较相等", None, True)
    check("5.3 指定 done=True", None, True)


# ══════════════ 题 6（中等）：field(default_factory=list) ══════════════
print("── 题 6：默认工厂 ──")


@dataclass
class Cart:
    """TODO 6：补全字段：owner: str、items: list[str] = field(default_factory=list)"""

    owner: str
    items: list[str] = field(default_factory=list)


try:
    c1 = Cart("张三")
    c2 = Cart("李四")
    c1.items.append("苹果")
    check("6.1 owner 字段", c1.owner, "张三")
    check("6.2 c1 有 1 件商品", len(c1.items), 1)
    check("6.3 c2 不受影响（不共享列表）", c2.items, [])
except (TypeError, AttributeError):
    check("6.1 owner 字段", "未完成（Cart 还没补全）", "张三")
    check("6.2 c1 有 1 件商品", None, 1)
    check("6.3 c2 不受影响（不共享列表）", None, [])


# ══════════════ 题 7（中等）：__post_init__ 校验 ══════════════
print("── 题 7：__post_init__ ──")


@dataclass
class User:
    name: str

    def __post_init__(self):
        # TODO 7：name 为空字符串时 raise ValueError("名字不能为空")
        if not self.name:
            raise ValueError("名字不能为空")


check("7.1 正常创建", User("张三").name, "张三")
try:
    User("")
    print("[X] 7.2 空名字应抛 ValueError：没有抛异常")
except ValueError:
    print("[OK] 7.2 空名字抛 ValueError")


# ══════════════ 题 8（挑战）：dataclass + 方法综合 ══════════════
print("── 题 8：课程选课（综合） ──")


@dataclass
class Course:
    """
    TODO 8 补全：
      字段：name: str、students: list[str] = field(default_factory=list)
      方法 enroll(self, student: str) -> None：把学生加入列表；已存在则忽略（不重复添加）
      方法 count(self) -> int：返回学生人数
    """

    name: str
    students: list[str] = field(default_factory=list)

    def enroll(self, student: str) -> None:
        if student not in self.students:
            self.students.append(student)

    def count(self) -> int:
        return len(self.students)


try:
    course = Course("Python 基础")
    course.enroll("张三")
    course.enroll("李四")
    course.enroll("张三")          # 重复，应被忽略
    check("8.1 去重后人数", course.count(), 2)
    check("8.2 学生列表", course.students, ["张三", "李四"])
    c2 = Course("Agent 开发")
    check("8.3 另一个课程不受影响", c2.students, [])
except (TypeError, AttributeError):
    check("8.1 去重后人数", "未完成（Course 还没补全）", 2)
    check("8.2 学生列表", None, ["张三", "李四"])
    check("8.3 另一个课程不受影响", None, [])
