# Day 5：模块与依赖

- **日期**：2026-12-17
- **所属阶段**：第 1 周 · Python 基础 I
- **今日目标**：掌握 `import`、自定义模块与包、`if __name__ == "__main__"`；理解 `uv` / `pyproject.toml` 依赖管理
- **验收产出**：把前 4 天代码拆成多文件项目并跑通（`python-basics/day05/gradebook/`）

---

## 一、今日文件

```
python-basics/day05/
├── modules_demo.py      ← 演示代码（看 + 改，运行：uv run day05/modules_demo.py）
├── my_tools.py          ← 自定义模块示例（运行：uv run day05/my_tools.py）
├── extra_practice.py    ← 加练 6 题（运行：uv run day05/extra_practice.py）
└── gradebook/           ← 今日练习：多文件成绩报告项目
    ├── __init__.py      ← 标识 gradebook 是一个包
    ├── stats.py         ← 统计函数（补全 2 个 TODO）
    ├── report.py        ← 报告格式化（已写好）
    └── main.py          ← 入口（补全 2 个 import TODO，运行：uv run day05/gradebook/main.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day05/my_tools.py
uv run day05/modules_demo.py
uv run day05/gradebook/main.py
uv run day05/extra_practice.py
```

---

## 二、知识点详解

### 1. import 的三种写法（对照 JS）

| Python | 用法 | JS 对照 |
|---|---|---|
| `import math` | `math.sqrt(16)` | `import * as math from 'math'` |
| `from math import sqrt` | `sqrt(16)` | `import { sqrt } from 'math'` |
| `import datetime as dt` | `dt.date(...)` | `import * as dt from 'datetime'` |
| `from math import sqrt as s` | `s(16)` | `import { sqrt as s } from 'math'` |

- 标准库（Python 自带，直接用不用装）：`math`、`random`、`datetime`、`json`、`pathlib`、`os`、`sys` 等
- 第三方库（要 `uv add` 安装）：`openai`、`fastapi`、`pydantic` 等
- 自定义模块：自己写的 `.py` 文件

> 和 JS 不同，Python 的 `import` 不是把整个模块执行一遍并取 `export`，而是「执行模块顶层代码一次，然后把模块对象绑定到名字上」。

### 2. 自定义模块

- 一个 `.py` 文件就是一个模块，**模块名 = 文件名去掉 `.py`**
- 同目录下的 `my_tools.py`，在别的文件里写 `import my_tools` 即可用里面的函数和变量：`my_tools.double(3)`、`my_tools.MODULE_NAME`
- 也可以只导入其中某个名字：`from my_tools import double`
- **导入时，模块顶层的代码会执行一次**（所以模块顶层一般只放函数定义、常量，别放会打印或干副作用的代码）

### 3. 包（package）

- 一个带 `__init__.py` 的目录就是一个包，用来把多个模块组织在一起（≈ JS 的一个文件夹 + 入口文件）
- 导入包里的模块：`from gradebook import stats` 或 `from gradebook.stats import top_student`

```
gradebook/
├── __init__.py     ← 标识这是一个包（可以写说明或统一导出）
├── stats.py        ← gradebook.stats 模块
├── report.py       ← gradebook.report 模块
└── main.py         ← 入口脚本
```

### 4. `if __name__ == "__main__"`（重点）

`__name__` 是 Python 自动给每个模块设的变量：

- **直接运行这个文件**时：`__name__ == "__main__"`
- **被别的文件 import 时**：`__name__ == 模块名`（如 `__name__ == "my_tools"`）

所以：

```python
if __name__ == "__main__":
    # 这里的代码只在「直接运行本文件」时执行
    # 被 import 时不会执行
```

用途：把「测试代码 / 程序入口」放在这里，**别人 import 你的模块时不会顺手把程序跑起来**。
对照 JS：JS 模块顶层代码 import 时也会执行，没有直接等价物；可以类比成「只在作为入口文件时执行」。

验证：运行 `uv run day05/my_tools.py` 会打印 `正在直接运行 my_tools.py...`；而运行 `uv run day05/modules_demo.py`（里面 `import my_tools`）时不会打印。

### 5. 导入路径小坑（`sys.path` 模块搜索路径）

**核心**：`import xxx` 是在 `sys.path` 清单的每个目录里找 `xxx.py` 或 `xxx/__init__.py`，找不到就报 `ModuleNotFoundError`。
**关键规则**：运行脚本时，`sys.path` 第一项 = **入口脚本所在目录**（不是 `cd` 的目录）。对照 JS：Node 写 `./stats.js` 是相对路径，Python 没有路径概念，全靠搜索清单。

以 `day05/` 为例，不同入口能导入的范围不同：

| 运行入口 | 第一项 | 可导入 |
|---|---|---|
| `day05/modules_demo.py` | `day05/` | `my_tools`（同级）、`gradebook.stats`（子目录包） |
| `day05/gradebook/main.py` | `day05/gradebook/` | `stats`、`report`（同级）；`from gradebook import stats` ❌ |

要点：
- 默认能导入的是入口目录下的内容（**同目录文件 + 子目录包**）；兄弟目录（如 `day04/`）、上级目录不行
- 跨目录的办法：① 入口放共同顶层目录，或用 `python -m 包.模块`（最常用）② `sys.path.append(...)` / `PYTHONPATH`（理解用）③ `uv add -e .` 安装成包（正规项目）
- 查看清单：`import sys; print(sys.path)`；`python -c` / `-m` 时第一项是当前工作目录
- 报错排查：文件名、入口位置、目标目录是否在清单里

### 6. 依赖管理：uv 与 pyproject.toml（对照前端）

| 概念 | Python (uv) | 前端 (npm/pnpm) |
|---|---|---|
| 项目配置 + 依赖声明 | `pyproject.toml` | `package.json` |
| 锁文件（精确版本） | `uv.lock` | `package-lock.json` |
| 依赖安装目录（隔离环境） | `.venv/` | `node_modules/` |
| 安装依赖 | `uv add rich` | `npm install xxx` |
| 移除依赖 | `uv remove rich` | `npm uninstall xxx` |
| 按锁文件恢复全部依赖 | `uv sync` | `npm ci` |
| 在项目环境里运行命令 | `uv run xxx.py` | `npx / npm run` |

本项目的 `pyproject.toml`：

```toml
[project]
name = "python-basics"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = []      ← uv add 新依赖会自动写到这里
```

- `uv add 包名`：下载安装到 `.venv`，同时更新 `pyproject.toml` 和 `uv.lock`
- `uv run`：自动确保依赖已安装，再用虚拟环境里的 Python 执行
- 老式项目用 `requirements.txt` + `pip install -r requirements.txt`，现在新项目优先用 `pyproject.toml` + `uv`

### 7. 常见标准库模块速查（混个脸熟即可）

查看全部内置模块：`import sys; print(sys.stdlib_module_names)`。

| 分类 | 模块 | 用途 | JS 对照 |
|---|---|---|---|
| 数学 | `math` | 开方、取整、常量（`sqrt`、`floor`、`pi`） | `Math` |
| | `random` | 随机数 `randint`、`choice`、`shuffle` | `Math.random` |
| | `statistics` | `mean`、`median`、`mode` | — |
| | `decimal` | 精确小数（金额计算，避免浮点误差） | — |
| 文本 | `re` | 正则表达式 | JS RegExp |
| 日期 | `datetime` | 日期时间、格式化、时间差 | JS Date（更全） |
| | `time` | 时间戳、`sleep`、计时 | `Date.now()` / `setTimeout` |
| 文件系统 | `pathlib` | 路径拼接、读写（现代推荐） | `node:path` + `fs` |
| | `os` | 环境变量 `os.environ`、目录操作 | `process.env` |
| | `shutil` | 复制/移动/删除目录 | `fs.cp` / `fs.rm` |
| | `sys` | 命令行参数 `sys.argv`、`sys.path` | `process.argv` |
| | `subprocess` | 执行外部命令 | `child_process` |
| | `tempfile` | 临时文件/目录 | `os.tmpdir()` |
| 数据格式 | `json` | JSON 读写 `loads` / `dumps` | 内置 `JSON` |
| | `csv` | CSV 读写 | 需第三方库 |
| | `tomllib` | 读取 TOML（3.11+） | — |
| | `hashlib` | MD5 / SHA 哈希 | `crypto` |
| | `uuid` | 生成唯一 ID | `crypto.randomUUID()` |
| | `base64` | Base64 编解码 | `btoa` / `atob` |
| | `urllib.parse` | URL 解析、query 拼接 | `URL` / `URLSearchParams` |
| 数据工具 | `collections` | `Counter`（计数）、`defaultdict`、`deque` | lodash 部分功能 |
| | `itertools` | 组合/排列/链式迭代 | lodash |
| | `functools` | `lru_cache`（缓存）、`partial` | `_.memoize` |
| | `dataclasses` | 快速定义数据类（Day 7 用） | TS class/interface |
| | `typing` | 类型注解 `list[str]`、`Optional` | TS 类型 |
| | `enum` | 枚举 | TS enum |
| | `copy` | 深拷贝 `copy.deepcopy` | `structuredClone` |
| 并发网络 | `asyncio` | 异步（Day 9 重点） | Promise / async-await |
| | `concurrent.futures` | 线程池 / 进程池 | `Promise.all` + worker |
| | `threading` / `multiprocessing` | 线程 / 多进程 | Web Worker |
| | `urllib.request` | 发 HTTP 请求（实际项目用 `httpx` / `requests`） | `fetch` |
| 调试日志 | `logging` | 日志（D19、D29 用到） | winston / pino |
| | `argparse` | 命令行参数解析 | commander |
| | `unittest` | 单元测试（更多用第三方 `pytest`） | jest |
| | `timeit` / `traceback` | 计时 / 打印异常堆栈 | `console.time` / stack |
| | `sqlite3` | 内置轻量数据库 | — |

**先混个脸熟就够的 10 个**：`json`、`pathlib`、`datetime`、`os`、`sys`、`re`、`collections`、`functools`、`asyncio`、`logging`——覆盖后面 80% 的场景，具体用法到用时查文档。

结合学习路线后续会重点用到的：

| 时间 | 模块 |
|---|---|
| Day 6 | `pathlib`、`json`、`os`、`sys`、`datetime` |
| Day 7-8 | `dataclasses`、`typing`、`functools`、`contextlib`、`itertools` |
| Day 11+ | `os`（读 `.env`）、`pathlib`、`json`、`logging`、`asyncio` |
| RAG 阶段 | `re`、`hashlib`、`collections` |

---

## 三、演示代码运行结果

`uv run day05/my_tools.py`（直接运行本文件）：

```
正在直接运行 my_tools.py，__name__ = __main__
6
HI!
```

`uv run day05/modules_demo.py`（`import my_tools` 不会触发上面的打印）：

```
4.0
3
2
2026-12-17
3
my_tools
6
HELLO!
[('b', 2), ('a', 1)]
('b', 2)
__main__
```

> 其中 `randint(1, 6)` 每次运行结果随机，上面示例为 `2`。

---

## 四、今日练习：多文件成绩报告项目（`day05/gradebook/`）

把 Day 3 的 `grades.py` 和 Day 4 的工具函数拆成多文件项目：

- `stats.py`：统计计算（平均分 / 最高分 / 排名 / 优秀筛选）
- `report.py`：只负责拼装报告文本（已写好，不用改）
- `main.py`：入口，通过 `import` 组装两个模块并打印报告

**需要补全的 TODO（共 4 个）**：
1. `stats.py` TODO 1：`average(scores)` → `sum(scores.values()) / len(scores)`
2. `stats.py` TODO 2：`excellent(scores, threshold=85)` → 用列表推导式筛出 `score >= threshold` 的姓名
3. `main.py` TODO 1：`from stats import average, top_student, ranking, excellent`
4. `main.py` TODO 2：`from report import format_report`

> 补全前运行 `main.py` 会报 `NameError: name 'average' is not defined`，这是正常的——说明 import 还没写。

**预期输出**：

```
=== 成绩报告 ===
学生名单：张三、李四、王五、赵六、钱七
平均分：86.6
最高分：李四（92 分）
成绩排名：
  1. 李四：92 分
  2. 赵六：90 分
  3. 钱七：88 分
  4. 张三：85 分
  5. 王五：78 分
优秀学生（>=85）：张三、李四、赵六、钱七
```

**加练**（`extra_practice.py`，6 题）：`import math` / `from math import sqrt` / 导入自定义模块 / `as` 别名 / `__name__` / 导入包里的模块

**完成情况**（✅ 2026-12-17 验收通过）：
- [x] `stats.py` TODO 1~2 补全
- [x] `main.py` TODO 1~2 补全，输出与预期一致
- [x] 加练 1~6 题全部 `[OK]`（6/6）
- [ ] 动手改：直接运行 `my_tools.py` 和 `modules_demo.py`，观察 `__name__` 与 `if __name__` 块的差异；试一次 `uv add`（可选，例如 `uv add rich` 后 `uv run python -c "import rich; print(rich.__version__)"`，再 `uv remove rich`）

完成后的核心代码：

`stats.py`：
```python
def average(scores):
    return sum(scores.values()) / len(scores)

def excellent(scores, threshold=85):
    return [name for name, score in scores.items() if score >= threshold]
```

`main.py`：
```python
from stats import average, top_student, ranking, excellent
from report import format_report
```

运行结果（与预期一致）：

```
=== 成绩报告 ===
学生名单：张三、李四、王五、赵六、钱七
平均分：86.6
最高分：李四（92 分）
成绩排名：
  1. 李四：92 分
  2. 赵六：90 分
  3. 钱七：88 分
  4. 张三：85 分
  5. 王五：78 分
优秀学生（>=85）：张三、李四、赵六、钱七
```

验收点评：
- `stats.py` 两个函数一次写对：`average` 复用 Day 3 的写法，`excellent` 正确使用默认参数 `threshold=85`（没有把 85 写死在推导式里）
- `main.py` 两行 import 写法正确：同目录模块用 `from stats import ...`，符合「入口脚本所在目录在 `sys.path`」的规则
- 加练 6 题全对：`import math`、`from math import sqrt`、`import my_tools as mt`、`from gradebook.stats import top_student` 四种导入写法都会了；`__name__` 直接运行时是 `"__main__"` 也理解了
- 遇到并修复了 `form` 拼写错误（`SyntaxError`），记住 `import` 语句的关键字是 `from`

---

## 五、验收标准

- [x] 能写出 `import x`、`from x import y`、`import x as z` 三种导入方式
- [x] 能说出 `if __name__ == "__main__"` 的作用（直接运行 vs 被 import 的区别）
- [ ] 能解释 `pyproject.toml`、`uv.lock`、`.venv` 分别对应前端的什么
- [x] `uv run day05/gradebook/main.py` 输出符合预期
- [x] `uv run day05/extra_practice.py` 全部 `[OK]`

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

- **`__name__` 的值**：直接运行脚本时为 `"__main__"`；被 import 时为模块名（`import my_tools` → `"my_tools"`；包内模块 → `"gradebook.stats"`；包本身 → `"gradebook"`）。`if __name__ == "__main__":` 就是判断「我是不是被直接运行的入口文件」，对照 JS 的 `require.main === module`
- **import 是拼写关键字**：写成了 `form my_tools import double` 报 `SyntaxError`，正确是 `from`
- **模块搜索路径 `sys.path`**：`import xxx` 是在 `sys.path` 清单的每个目录里找 `xxx.py` 或 `xxx/__init__.py`；运行脚本时清单第一项 = 入口脚本所在目录，所以默认能导入同目录文件 + 子目录包，兄弟/上级目录不行（详见知识点 5）

---

## 七、明日预告：Day 6 · 文件 / JSON / 异常

- `with open(...)` 读写文本文件、`pathlib` 路径操作
- `json.dumps` / `json.loads`、JSON 文件读写
- `try / except / finally`、自定义异常
- 验收产出：命令行待办工具，数据持久化到 JSON
