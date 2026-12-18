# Day 6：文件 / JSON / 异常

- **日期**：2026-12-18
- **所属阶段**：第 2 周 · Python 基础 II
- **今日目标**：掌握 `with open` 读写文件、`pathlib` 路径操作、`json` 读写、`try / except` 异常处理与自定义异常
- **验收产出**：命令行待办工具，数据持久化到 JSON（`python-basics/day06/todo.py`）

---

## 一、今日文件

```
python-basics/day06/
├── file_json_demo.py    ← 演示代码（看 + 改，运行：uv run day06/file_json_demo.py）
├── todo.py              ← 今日练习（补全 6 个 TODO，运行：uv run day06/todo.py list）
└── extra_practice.py    ← 加练 8 题（运行：uv run day06/extra_practice.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day06/file_json_demo.py
uv run day06/extra_practice.py
uv run day06/todo.py list
uv run day06/todo.py add 学习 Python
uv run day06/todo.py done 1
uv run day06/todo.py remove 2
```

> 演示和练习会在 `day06/` 下生成 `demo_data/`、`todos.json`，属于运行产物，已加入 `.gitignore`。

---

## 二、知识点详解

### 1. `with open` 读写文本文件

```python
# 写（"w" 会覆盖原文件）
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")

# 读（默认模式 "r"）
with open("notes.txt", encoding="utf-8") as f:
    content = f.read()
```

- `with` 块结束时**自动关闭文件**（不用手动 `f.close()`），比 JS 的 `fs.readFileSync` 多一层资源管理概念
- 一定写 `encoding="utf-8"`，否则 Windows 默认 GBK 可能中文乱码
- 模式：`"r"` 读（默认）、`"w"` 写（清空重写）、`"a"` 追加
- 读完想按行：`content.splitlines()`（或 `for line in f:` 逐行读）

### 2. `pathlib` 路径操作（现代推荐，≈ Node `path` + `fs`）

```python
from pathlib import Path

data_dir = Path(__file__).resolve().parent / "demo_data"   # 本脚本所在目录下
data_dir.mkdir(exist_ok=True)                              # 不存在就创建

p = data_dir / "notes.txt"        # / 用来拼接路径（≈ path.join）
p.exists()                        # 是否存在
p.name                            # "notes.txt"
p.suffix                          # ".txt"
p.parent.name                     # "demo_data"
p.read_text(encoding="utf-8")     # 直接读全文
p.write_text("你好", encoding="utf-8")  # 直接写文本
p.unlink()                        # 删除文件
```

> 用 `Path(__file__).resolve().parent` 定位数据文件：不管在哪个目录运行脚本都能找到，不依赖当前工作目录。

### 3. `json`：Python 对象 ⇄ JSON（≈ `JSON.parse` / `JSON.stringify`）

| Python | 作用 | JS 对照 |
|---|---|---|
| `json.dumps(obj)` | Python 对象 → JSON **字符串** | `JSON.stringify` |
| `json.loads(text)` | JSON **字符串** → Python 对象 | `JSON.parse` |
| `json.dump(obj, f)` | 写到**文件** | — |
| `json.load(f)` | 从**文件**读 | — |

```python
json_text = json.dumps(student, ensure_ascii=False, indent=2)
parsed = json.loads(json_text)

with open(path, "w", encoding="utf-8") as f:
    json.dump(student, f, ensure_ascii=False, indent=2)
with open(path, encoding="utf-8") as f:
    loaded = json.load(f)
```

- **`ensure_ascii=False`**：中文原样输出（默认 `True` 会把中文变成 `张三`）
- `indent=2`：格式化缩进，文件可读（≈ `JSON.stringify(obj, null, 2)`）
- 类型对应：dict ⇄ object、list ⇄ array、str ⇄ string、int/float ⇄ number、`True/False` ⇄ `true/false`、`None` ⇄ `null`

### 4. `try / except`：捕获异常

```python
try:
    n = int("abc")          # 出错的代码
except ValueError as e:
    print(f"转换失败：{e}")
```

- 常见内置异常：

| 异常 | 什么时候出现 |
|---|---|
| `ValueError` | 类型对但值不对（`int("abc")`） |
| `TypeError` | 类型不对（`"1" + 1`） |
| `KeyError` | 字典键不存在 |
| `IndexError` | 列表索引越界 |
| `ZeroDivisionError` | 除以 0 |
| `FileNotFoundError` | 文件不存在（`OSError` 子类） |
| `json.JSONDecodeError` | JSON 字符串解析失败 |

- 一次捕获多种：`except (ValueError, TypeError):`
- 完整结构：`try / except / else / finally` —— `else` 没异常时执行，`finally` 无论怎样都执行
- 不要写裸 `except:`（会连键盘中断、拼写错误都吞掉，掩盖问题）；只捕获预期的那几种异常
- 捕获后把错误信息返回/打印给用户，而不是让程序直接崩掉

### 5. 主动 `raise` 与自定义异常

```python
class ScoreError(Exception):
    """自定义异常：继承 Exception"""

def check_score(score):
    if score < 0 or score > 100:
        raise ScoreError(f"分数 {score} 超出范围 0~100")
    return score

try:
    check_score(120)
except ScoreError as e:
    print(f"捕获自定义异常：{e}")
```

- 业务规则不满足时自己 `raise`；调用方用 `except 自定义异常` 统一处理
- 对照 JS：`class ScoreError extends Error {}` + `throw new ScoreError(...)`

---

## 三、演示代码运行结果（file_json_demo.py）

```
第一行：你好，文件！
第二行：Day 6
True
notes.txt
.txt
demo_data
['第一行：你好，文件！', '第二行：Day 6']
{
  "name": "张三",
  "age": 20,
  "skills": [
    "Python",
    "JS"
  ],
  "active": true
}
张三 Python
True
转换失败：invalid literal for int() with base 10: 'abc'
除零错误：division by zero
文件不存在，已捕获 FileNotFoundError
键不存在：'b'
转换成功：42
finally：不管成不成功都会执行
12 None None
捕获自定义异常：分数 120 超出范围 0~100
95
```

---

## 四、今日练习：命令行待办工具（`day06/todo.py`）

数据持久化到 `day06/todos.json`（JSON 数组）：

```json
[
  {
    "text": "学习 Python",
    "done": false
  }
]
```

支持命令：

| 命令 | 作用 |
|---|---|
| `uv run day06/todo.py list` | 打印列表（不带参数默认也是 list） |
| `uv run day06/todo.py add <内容>` | 添加待办 |
| `uv run day06/todo.py done <序号>` | 标记完成 |
| `uv run day06/todo.py remove <序号>` | 删除 |

`main()` 命令解析已经写好，**需要补全 6 个 TODO**：

1. `load_todos()`：读 `todos.json`；文件不存在 → 返回 `[]`；JSON 损坏 → 打印提示并返回 `[]`
2. `save_todos(todos)`：写入 JSON（`ensure_ascii=False, indent=2`）
3. `add_todo(text)`：追加 `{"text": text, "done": False}` 并保存
4. `list_todos()`：打印编号列表（空列表打印提示；`[x]` 完成 / `[ ]` 未完成）
5. `mark_done(index)`：第 index 条（从 1 数）标记完成；越界 `raise TodoError(...)`
6. `remove_todo(index)`：删除第 index 条；越界 `raise TodoError(...)`

**预期运行效果**：

```
$ uv run day06/todo.py list
待办列表为空，用 add 添加一条吧
$ uv run day06/todo.py add 学习 Python
已添加：学习 Python
$ uv run day06/todo.py add 写 Day6 练习
已添加：写 Day6 练习
$ uv run day06/todo.py list
1. [ ] 学习 Python
2. [ ] 写 Day6 练习
$ uv run day06/todo.py done 1
已完成：学习 Python
$ uv run day06/todo.py list
1. [x] 学习 Python
2. [ ] 写 Day6 练习
$ uv run day06/todo.py remove 2
已删除：写 Day6 练习
$ uv run day06/todo.py list
1. [x] 学习 Python
$ uv run day06/todo.py done 99
操作失败：序号 99 不存在（当前共 1 条）
$ uv run day06/todo.py done abc
序号必须是数字
```

**加练**（`extra_practice.py`，8 题）：`json.loads` / `json.dumps` 中文不转义 / 捕获 `ValueError` / `ZeroDivisionError` / `KeyError` / 自定义异常 / `pathlib` 写文件再读回 / 安全读取 JSON 文件

**完成情况**（✅ 2026-12-18 验收通过）：
- [x] TODO 1~6 补全，`add / list / done / remove` 全部跑通
- [x] `todos.json` 生成且格式正确（中文不转义、缩进 2 格）
- [x] 加练 1~8 题全部 `[OK]`（12/12）
- [x] 额外：破坏 `todos.json` 后运行 `list` 提示「todos.json 内容损坏，已按空列表处理」并按空列表处理

完成后的核心代码：

`todo.py`：
```python
def load_todos():
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("todos.json 内容损坏，已按空列表处理")
        return []

def save_todos(todos):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

def add_todo(text):
    todos = load_todos()
    todos.append({"text": text, "done": False})
    save_todos(todos)
    print(f"已添加：{text}")

def list_todos():
    todos = load_todos()
    if not todos:
        print("待办列表为空，用 add 添加一条吧")
    else:
        for i, todo in enumerate(todos, start=1):
            mark = "x" if todo["done"] else " "
            print(f"{i}. [{mark}] {todo['text']}")

def mark_done(index):
    todos = load_todos()
    if index < 1 or index > len(todos):
        raise TodoError(f"序号 {index} 不存在（当前共 {len(todos)} 条）")
    todos[index - 1]["done"] = True
    save_todos(todos)
    print(f"已完成：{todos[index - 1]['text']}")

def remove_todo(index):
    todos = load_todos()
    if index < 1 or index > len(todos):
        raise TodoError(f"序号 {index} 不存在（当前共 {len(todos)} 条）")
    todo = todos.pop(index - 1)
    save_todos(todos)
    print(f"已删除：{todo['text']}")
```

`extra_practice.py` 题 8：
```python
def load_json_file(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
```

验证结果：
```
$ todo.py list → 待办列表为空，用 add 添加一条吧
$ todo.py add "study Python" → 已添加：study Python
$ todo.py add "write day06" → 已添加：write day06
$ todo.py list → 1. [ ] study Python / 2. [ ] write day06
$ todo.py done 1 → 已完成：study Python
$ todo.py list → 1. [x] study Python / 2. [ ] write day06
$ todo.py remove 2 → 已删除：write day06
$ todo.py done 99 → 操作失败：序号 99 不存在（当前共 1 条）
$ todo.py done abc → 序号必须是数字
```
`todos.json` 内容：数组 + 中文原样 + 2 格缩进，符合要求；损坏 JSON 时提示并按空列表处理。

验收点评：
- 6 个 TODO 全部正确：`load_todos` 正确捕获 `FileNotFoundError` 和 `JSONDecodeError`，`save_todos` 用 `ensure_ascii=False, indent=2`，增删改查逻辑和越界校验都符合要求
- 越界判断 `index < 1 or index > len(todos)` 正确覆盖了负数/0/超上界
- `remove_todo` 按提示先 `pop` 取出再保存，顺序正确
- 加练 8 题全对；题 8 一开始用 `path.read_text` 只读了字符串没解析、也没 return，改成 `json.load(f)` 后通过（详见下方笔记）
- 小清理：`load_todos` 里占位提示 `print("...")` 已改成有意义的「todos.json 内容损坏，已按空列表处理」；各函数末尾多余的 `pass` 可以删掉（不影响运行）

---

## 五、验收标准

- [x] 会用 `with open(..., encoding="utf-8")` 读写文本文件，知道 `with` 会自动关闭文件
- [x] 会区分 `json.dumps/loads`（字符串）和 `json.dump/load`（文件），知道 `ensure_ascii=False` 的作用
- [x] 会写 `try / except 指定异常 as e`，能说出至少 4 种常见异常
- [x] 会定义自定义异常并用 `raise` 抛出
- [x] `uv run day06/todo.py` 的 `add / list / done / remove` 全部跑通
- [x] `uv run day06/extra_practice.py` 全部 `[OK]`

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

- **`with open` 能读写 `.py` 文件吗？** 能。`.py` 本质就是普通文本文件，`open` 不关心扩展名。读源码没问题；写时注意 `"w"` 会先清空原文件（别拿正在写的练习脚本试），新建临时文件更安全。运行中的 `.py` 被改写只影响下次运行 / 下次 import，不影响当前进程（`__pycache__` 是编译缓存）
- **`Path(__file__).resolve().parent` 拆解**：
  - `__file__` = 当前脚本文件自身的路径（可能是相对路径，如 `day06\todo.py`）
  - `Path(...)` → 转成 Path 对象
  - `.resolve()` → 转成绝对路径并规范化（消除「相对谁」）
  - `.parent` → 取上一级目录（文件所在文件夹）
  - 合起来 =「当前脚本所在目录」，≈ Node 的 `__dirname`；`/ "todos.json"` 拼出同目录文件路径。**为什么不用 `"todos.json"`**：普通相对路径相对「敲命令时的 cwd」，换目录运行数据文件就跑偏；这个表达式永远锚定到脚本旁边
- **`with open(path, encoding="utf-8") as f:` 里的 `f` 不是字符串**：`f` 是 `open()` 返回的**文件对象**（文本模式下 `<class '_io.TextIOWrapper'>`）；`f.read()` 的返回值才是字符串。`path` 是路径（str 或 Path），`f` 是文件对象，`json.load(f)` 接收文件对象、`json.loads(str)` 接收字符串
- **`f.read()` vs `Path.read_text()`**：`read_text()` 是 pathlib 的便捷方法，内部等价于 `with open(...) as f: return f.read()`（自动打开+读取+关闭），适合小文件最省事；`with open` + `f.read()` 更底层可控（可逐行读、边读边处理）。两者都要显式写 `encoding="utf-8"`（不写默认用系统编码，Windows 下可能中文乱码）
- **写法踩坑（加练题 8）**：只写 `path.read_text(encoding="utf-8")` 有两个问题：①只读出字符串，没 `json.loads` 解析，结果也没 `return`，函数最后 `return []` 永远返回空；②`read_text` 不解析 JSON，所以根本不会抛 `json.JSONDecodeError`（该异常只来自 `json.loads` / `json.load`）。正确写法二选一：`text = path.read_text(...); return json.loads(text)` 或 `with open(...) as f: return json.load(f)`
- **类型区分**：`path.read_text()` / `f.read()` 返回 **str**；`json.loads(text)` / `json.load(f)` 返回 **list/dict 等 Python 对象**。记忆：**带 `s` 的 `loads`/`dumps` 吃/吐字符串，不带 `s` 的 `load`/`dump` 吃/写文件对象**
- **`json.load(f)` 和 `f.read()` 不一样**：`f.read()` 把文件内容原样读成**字符串**；`json.load(f)` 读内容 **+ 解析 JSON**，返回 list/dict 等对象。关系：`json.load(f) ≈ json.loads(f.read())`。同一个文件对象读一次指针就到末尾，先 `f.read()` 再 `json.load(f)` 会读到空内容报 `JSONDecodeError`（需要两种都用就重新 open 或 `text = f.read()` 后 `json.loads(text)`）
- **`json.dump()` 和 `f.write()` 不一样**：`f.write(s)` 只能写**字符串**（写 dict/list 报 `TypeError`），返回写入字符数；`json.dump(obj, f, ensure_ascii=False, indent=2)` 把 Python 对象转 JSON 直接写进文件，返回 `None`，等价于 `f.write(json.dumps(obj, ...))`。写普通文本用 `f.write`，写 JSON 文件用 `json.dump` 最省事

---

## 七、明日预告：Day 7 · 类与数据模型

- `class`、`__init__`、`self`、实例属性与方法
- 继承、`__str__`
- `dataclass` 简化数据类、类型注解
- 验收产出：用 dataclass 建模聊天消息 + 会话类
