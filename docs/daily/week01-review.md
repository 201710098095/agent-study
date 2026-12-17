# 第 1 周复盘：Python 基础 I（Day 1 ~ Day 5）

- **复盘日期**：2026-12-17
- **所属阶段**：第 1 周 · Python 基础 I
- **复盘方式**：先自己口述/手写回答「四、费曼自测」，再对照后面的参考答案；答不出的回到对应 dayXX.md 知识点

---

## 一、本周完成情况

| 天 | 主题 | 验收产出 | 状态 |
|---|---|---|---|
| D1 | 环境搭建 | 跑通 `hello.py`，能说出 venv 的作用 | ✅ |
| D2 | 类型与字符串 | BMI 计算器（`day02/bmi.py`） | ✅ |
| D3 | 容器与推导式 | 成绩统计（`day03/grades.py`）+ 加练 9 题 | ✅ |
| D4 | 流程控制与函数 | 5 个工具函数（`day04/tools.py`）+ 加练 8 题 | ✅ |
| D5 | 模块与依赖 | 多文件成绩报告（`day05/gradebook/`）+ 加练 6 题 | ✅ |

本周产出代码：

```
python-basics/
├── day01/   hello.py、test.py
├── day02/   types_demo.py、bmi.py
├── day03/   containers_demo.py、grades.py、extra_practice.py、test.py
├── day04/   functions_demo.py、tools.py、extra_practice.py
└── day05/   modules_demo.py、my_tools.py、extra_practice.py
             gradebook/（__init__.py、stats.py、report.py、main.py）
```

---

## 二、核心知识地图

### 1. 环境与运行（D1、D5）

| 概念 | 说明 | 前端对照 |
|---|---|---|
| `.venv/` | 项目隔离的 Python 环境（装的库都在这里） | `node_modules/` |
| `pyproject.toml` | 项目信息 + 依赖声明 | `package.json` |
| `uv.lock` | 锁定精确版本 | `package-lock.json` |
| `uv add / remove` | 安装 / 移除依赖，自动更新配置和锁文件 | `npm install / uninstall` |
| `uv run xxx.py` | 用项目虚拟环境的 Python 运行脚本 | `npx` |

### 2. 基础语法（D1、D2）

- 用**缩进**（4 空格）表示代码块，冒号后换行缩进 —— `IndentationError` 多半是缩进问题
- 类型：`int`、`float`、`str`、`bool`（`True` / `False` 首字母大写）、`None`（≈ null + undefined 合一）
- `input()` 返回的**永远是 `str`**，要算数必须 `int()` / `float()` 转换
- `f"{x:.2f}"` 保留 2 位小数（≈ `x.toFixed(2)`）
- `10 / 2 → 5.0`（除法永远 float）；`10 // 3 → 3` 整除；`10 % 3 → 1` 取余；`2 ** 3 → 8` 幂

### 3. 容器与推导式（D3）

| 容器 | 特点 | 关键操作 |
|---|---|---|
| `list` | 有序、可变、可重复 | `append`、切片 `[0:2]`、负数索引 `[-1]`、`in` |
| `tuple` | 有序、**不可变** | 解包 `x, y = point`；函数返回多值本质是元组 |
| `dict` | 键值对 | `d[k]`（不存在 KeyError）vs `d.get(k, 默认值)`、`items()` |
| `set` | 无序、去重 | `set(list)`、`&` 交集、`\|` 并集、`-` 差集；**空集合要写 `set()`** |

推导式（倒着读：来源 → 条件 → 结果）：

```python
[n ** 2 for n in numbers]                    # 映射 ≈ map
[n for n in numbers if n % 2 == 0]           # 筛选 ≈ filter
[n ** 2 for n in numbers if n % 2 == 0]      # 合体
{name: len(name) for name in names}          # 字典推导式
```

### 4. 函数（D4）

- `def` 定义、`return` 返回；**没写 `return` 返回 `None`**
- 默认参数 `def f(name, greeting="你好")`；**默认值不要用可变对象**（`[]` / `{}`），要用 `None` 占位
- 返回多值：`return min(numbers), max(numbers)` → 元组 → 解包
- `*args` → 元组（任意多个位置参数）；`**kwargs` → 字典（任意多个关键字参数）
- `lambda 参数: 表达式` ≈ JS 箭头函数；常作 `key`：`sorted(items, key=lambda x: x[1], reverse=True)`、`max(words, key=lambda w: len(w))`
- 作用域：函数内赋值 = 局部变量，不影响外层；读全局可以，改全局要 `global`（不推荐）

### 5. 模块与依赖（D5）

- 导入三种写法：`import math`、`from math import sqrt`、`import datetime as dt`
- 一个 `.py` 文件就是一个模块；带 `__init__.py` 的目录是包；`from gradebook.stats import top_student`
- `__name__`：直接运行 = `"__main__"`；被 import = 模块名（`"my_tools"` / `"gradebook.stats"`）
- `if __name__ == "__main__":` → 只在直接运行时执行的入口/测试代码
- `sys.path` 搜索清单：`import xxx` 在清单每个目录找 `xxx.py` 或 `xxx/__init__.py`；运行脚本时清单第一项 = **入口脚本所在目录**（同目录 + 子目录包能导入，兄弟/上级目录不行）
- 报 `ModuleNotFoundError`：查文件名、入口位置、目标目录是否在清单里

---

## 三、本周踩坑清单（重点复习）

1. `=` 赋值 vs `==` 比较；比较大小用 `>=`（Day 1）
2. 缩进不对报 `IndentationError`（Day 1）
3. `input()` 返回字符串，不转换直接算会出错（Day 2）
4. `int("abc")` 报 `ValueError`（Day 2）
5. 推导式顺序：产出在最前、来源在 `for` 后、条件在 `if` 后（Day 3）
6. 字典取值键不存在会 `KeyError`，不确定就用 `.get()`（Day 3）
7. 空集合是 `set()`，`{}` 是空字典（Day 3）
8. 默认参数 `=[]` 的共享对象坑，正确写法 `=None` + 函数内新建（Day 4）
9. `from` 拼成 `form` → `SyntaxError`（Day 5）
10. 同一模块在不同入口下的导入写法不同（`from stats import` vs `from gradebook import stats`，Day 5）
11. `items[len(items) - 1]` 可用 `items[-1]` 简化（Day 4 点评）

---

## 四、费曼自测（先自己回答，再看答案）

### 题目

1. `.venv`、`pyproject.toml`、`uv.lock` 分别对应前端的什么？`uv run` 做了什么？
2. Python 的 `bool` 和 `None` 怎么写？和 JS 有什么不同？
3. `input("请输入：")` 返回什么类型？为什么 BMI 计算器要写 `float(input(...))`？
4. `10 / 2`、`10 // 2`、`10 % 2`、`2 ** 3` 分别输出什么？
5. `list` 和 `tuple` 的区别？函数 `return a, b` 实际返回什么？
6. 空集合怎么写？为什么不能写 `{}`？
7. `d["key"]` 和 `d.get("key", 默认值)` 有什么区别？
8. 把普通 for 循环 + append 压缩成推导式：`result = []` / `for n in nums:` / `if n > 2:` / `append(n * 10)` —— 推导式怎么写？怎么倒着读？
9. 函数没写 `return` 返回什么？
10. `def f(item, bucket=[])` 有什么问题？正确写法是什么？为什么 JS 没这个坑？
11. `*args` 和 `**kwargs` 分别打包成什么类型？
12. `sorted(words, key=lambda w: len(w))` 里的 `key=lambda ...` 是什么意思？
13. `if __name__ == "__main__":` 里的代码什么时候执行、什么时候不执行？
14. 运行 `day05/gradebook/main.py` 时，为什么 `from stats import ...` 能成功，`from gradebook.stats import ...` 反而失败？
15. Python 作用域：函数内写 `x = 1` 会改变外面的 `x` 吗？

### 参考答案

1. `.venv` ≈ `node_modules`；`pyproject.toml` ≈ `package.json`；`uv.lock` ≈ lock 文件（package-lock.json）。`uv run` 会先确保依赖已安装，再用虚拟环境里的 Python 执行脚本。
2. `True` / `False` 首字母大写；空值是 `None`（JS 的 null 和 undefined 合一）。
3. 返回 `str`。字符串不能做数学运算，`float()` 把用户输入的 `"70"` 转成数字 `70.0`。
4. `5.0`、`5`、`0`、`8`（`/` 永远返回 float）。
5. `list` 可变，`tuple` 不可变；`return a, b` 实际返回一个元组 `(a, b)`，可用 `x, y = f()` 解包。
6. `set()`；因为 `{}` 是空字典。
7. `d["key"]` 键不存在会报 `KeyError`；`d.get("key", 默认值)` 不存在时返回默认值（不传默认值则返回 `None`），更安全。
8. `[n * 10 for n in nums if n > 2]`；倒着读：「对 nums 里每个 n，如果 n > 2，就产出 n * 10」。
9. `None`。
10. 默认值 `[]` 只在 `def` 执行时创建一次，所有调用共享同一个列表，上次 `append` 的结果会残留到下次调用。正确写法：`bucket=None`，函数内 `if bucket is None: bucket = []`。JS 默认参数每次调用重新求值，所以没这个坑。
11. `*args` 打包成**元组**；`**kwargs` 打包成**字典**。
12. 告诉 `sorted` 按什么比较：对每个元素调用 `lambda w: len(w)` 得到「长度」作为排序依据（升序）。
13. 直接运行本文件时执行（`__name__ == "__main__"`）；被别的文件 import 时不执行（`__name__` 变成模块名）。
14. 因为运行 `main.py` 时 `sys.path` 第一项是 `main.py` 所在目录 `day05/gradebook/`，里面有 `stats.py` 所以 `from stats import` 找得到；但清单里没有 `day05/` 目录，Python 找不到名为 `gradebook` 的包，所以后者失败。
15. 不会。函数内赋值会新建一个局部变量，外层全局变量不受影响。

---

## 五、自查与补漏

- 自测 15 题：答对 ≥ 13 题视为本周通过；答错的题对照 dayXX.md 对应知识点重读并复述一遍
- 易错重点（后面 Agent 开发高频用到的）：**dict / list 操作**、**推导式**、**函数 + lambda**、**模块导入**

| 薄弱项 | 回看 |
|---|---|
| 环境 / venv / uv | day01.md、day05.md 知识点 6 |
| input、类型转换、f-string | day02.md 知识点 2~4 |
| 容器操作、推导式 | day03.md 知识点 2~6 |
| 函数、默认参数、lambda | day04.md 知识点 1~6 |
| import、`__name__`、`sys.path` | day05.md 知识点 1~5 |

---

## 六、下周（第 2 周 · Python 基础 II）预告

| 天 | 主题 | 验收产出 |
|---|---|---|
| D6 | 文件 / JSON / 异常 | 命令行待办工具，数据持久化到 JSON |
| D7 | 类与数据模型 | 用 dataclass 建模聊天消息 + 会话类 |
| D8 | 进阶特性（生成器 / 装饰器 / 上下文管理器） | 计时装饰器 + 分页生成器 |
| D9 | 异步 asyncio | 并发执行 3 个模拟延迟任务并计时 |
| D10 | Pydantic + 综合 | 命令行「模拟 API 对话」小脚本 |

> 重点吃透的两个点：**dict/list 数据结构**（本周已打基础）和 **async/await 异步**（下周 D9 开始）。
