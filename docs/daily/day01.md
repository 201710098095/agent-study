# Day 1：环境搭建 + 第一个 Python 脚本

- **日期**：2026-12-15
- **所属阶段**：第 1 周 · Python 基础 I
- **今日目标**：装好 Python 开发环境；创建虚拟环境；跑通第一个 Python 脚本；理解缩进语法
- **验收产出**：跑通 `hello.py`，能说出 venv 的作用

---

## 一、环境检查结果

| 项目 | 结果 | 说明 |
|---|---|---|
| Python | `python` → 3.11.4；`python3` / `py` → 3.14.3 | 本机有两个版本，本项目固定用 3.14 |
| uv | 本机未安装 → 已通过 `py -m pip install --user uv` 安装 0.13.15 | 现代 Python 包/环境管理工具 |
| uv 路径 | `C:\Users\tiane.li\AppData\Roaming\Python\Python314\Scripts\uv.exe` | 已加入用户 PATH（新开终端生效） |
| VS Code | 1.148.0 已安装 | 建议安装 Python、Ruff 扩展 |

---

## 二、今日操作命令（全部在 `python-basics/` 目录下执行）

```bash
# 1. 初始化 Python 项目（锁定 Python 3.14）
uv init python-basics --python 3.14

# 2. 精简 uv 默认生成的打包结构（删除 src/，简化 pyproject.toml）

# 3. 创建虚拟环境（生成 .venv/ 目录）
uv venv

# 4. 运行脚本（uv 会自动使用 .venv 环境）
uv run day01/hello.py
```

> 注：uv init 默认会生成一个 `src/` 打包结构，Day 1 用不上，已精简为脚本项目。

---

## 三、项目结构

```
agent-demo/
├── docs/
│   ├── 学习路线.md
│   └── daily/
│       └── day01.md              ← 本文档
└── python-basics/                ← Python 学习项目（第 1~2 周）
    ├── .venv/                    ← 虚拟环境（被 .gitignore 忽略）
    ├── .python-version           ← 锁定 Python 版本：3.14
    ├── .gitignore
    ├── pyproject.toml            ← 项目信息与依赖清单
    ├── README.md                 ← 项目用法说明
    └── day01/
        └── hello.py              ← 第一个 Python 脚本
```

---

## 四、知识点详解

### 1. 虚拟环境（venv）是什么 —— 今日验收点

- 给项目单独准备一套「Python 解释器环境 + 依赖库」
- 前端类比：类似 `node_modules`，但更彻底——连 Python 解释器都做了隔离
- 好处：
  1. A 项目装的库不会污染 B 项目，也不会污染系统全局
  2. 换电脑时靠 `pyproject.toml` 可以还原依赖
- 使用方式：用 `uv run xxx.py` 运行脚本时，uv 自动使用 `.venv` 里的环境，不需要手动激活
  （手动激活：`.venv\Scripts\activate`，暂时不用记）

### 2. uv 是什么

- 替代 pip + venv + requirements.txt 的一体化工具
- 常用命令：
  - `uv init` 初始化项目
  - `uv venv` 创建虚拟环境
  - `uv add 包名` 安装依赖（后面课会用到 openai、fastapi 等）
  - `uv run 文件.py` 在项目环境中运行

### 3. 缩进就是语法

- JS 用 `{ }` 划分代码块；Python 用 **冒号 `:` + 缩进（推荐 4 个空格）**
- 缩进错误会报 `IndentationError`，这是语法错误，不是格式问题
- 同一代码块内缩进必须一致；代码块结束靠「取消缩进」表示

```python
score = 85

if score >= 60:
    print("及格啦")        # 缩进了 → 属于 if 分支
else:
    print("不及格，加油")   # 缩进了 → 属于 else 分支

for i in range(3):         # range(3) → 0, 1, 2
    print(f"第 {i + 1} 次循环")
# 缩进结束

print("循环结束")           # 没有缩进 → 不在循环体内
```

### 4. 语法对照速记（JS → Python）

| JS | Python |
|---|---|
| `console.log(x)` | `print(x)` |
| `let name = "x"` | `name = "x"` |
| `` `你好 ${name}` `` | `f"你好 {name}"` |
| `for (let i=0; i<3; i++)` | `for i in range(3):` |
| `{ }` 代码块 | 冒号 + 换行缩进 |
| `[0, 1, 2]` | `[0, 1, 2]`（list 同字面量） |

---

## 五、今日代码（`python-basics/day01/hello.py`）

```python
print("Hello, Agent 开发！")

name = "前端同学"
day = 1
print(f"你好，{name}！这是你学习 Python 的第 {day} 天。")

score = 85

if score >= 60:
    print("及格啦")
else:
    print("不及格，加油")

for i in range(3):
    print(f"第 {i + 1} 次循环")

print("循环结束 —— 这一行没有缩进，所以不在循环体内")
```

运行结果：

```
Hello, Agent 开发！
你好，前端同学！这是你学习 Python 的第 1 天。
及格啦
第 1 次循环
第 2 次循环
第 3 次循环
循环结束 —— 这一行没有缩进，所以不在循环体内
```

---

## 六、动手练习（✅ 2026-12-16 全部完成）

- [x] **任务 1**：把名字改成自己，用变量存"目标"，输出：`我要在 10 周内学会 Agent 开发`
- [x] **任务 2**：用 `for` 循环 + 缩进打印 5 行 `*` 三角形（提示：`"*" * i`）
- [x] **任务 3**：触发并读懂缩进报错（`IndentationError: expected an indented block after 'for' statement`）

**验收标准**：
- [x] `uv run day01/hello.py` 能正常运行并看到预期输出
- [x] 能用自己的话解释 venv 的作用
- [x] 能看出缩进错误属于什么类型的错误

练习中使用到的代码片段：

```python
goal = "在 10 周内学会 Agent 开发"
print(f"我要{goal}")

for i in range(5):
    print("*" * (i + 1))
```

---

## 七、今日问题与收获（个人笔记）

- **坑 1：`=` 与 `==`**：条件判断时把 `>=` 写成了 `==`。`=` 是赋值，`==` 是「是否相等」，比较大小要用 `>=`；`score == 60` 会导致 70 分反而判为不及格
- **坑 2：`IndentationError`**：`for` 后面下一行的循环体必须缩进，写成顶格会报
  `IndentationError: expected an indented block after 'for' statement on line XX`
  —— 缩进在 Python 里是语法而非格式
- **缩进规范**：统一用 4 个空格（不要混用 Tab），冒号后换行 + 缩进即进入代码块，取消缩进即离开代码块

---

## 八、明日预告：Day 2 · 类型与字符串

- int / float / str / bool / None
- f-string 格式化
- `input()` 读取用户输入
- 类型转换（`int("123")`、`str(123)`）
- 验收产出：命令行 BMI 计算器
