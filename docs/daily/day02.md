# Day 2：类型与字符串

- **日期**：2026-12-16
- **所属阶段**：第 1 周 · Python 基础 I
- **今日目标**：掌握 Python 基本类型、字符串操作、f-string 格式化、`input()` 与类型转换
- **验收产出**：命令行 BMI 计算器（`python-basics/day02/bmi.py`）

---

## 一、今日文件

```
python-basics/day02/
├── types_demo.py   ← 演示代码（看 + 改，运行：uv run day02/types_demo.py）
└── bmi.py          ← 今日练习（补全 TODO，运行：uv run day02/bmi.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day02/types_demo.py
uv run day02/bmi.py
```

---

## 二、知识点详解

### 1. 基本类型（对照 JS）

| Python | 示例 | 说明 | JS 对照 |
|---|---|---|---|
| `str` | `"Agent"` | 字符串 | string |
| `int` | `1` | 整数 | number（JS 不区分整数/小数） |
| `float` | `1.75` | 浮点数（小数） | number |
| `bool` | `True` / `False` | 布尔值，**首字母必须大写** | boolean（小写 true/false） |
| `None` | `None` | 空值 | null + undefined 合一 |

查看类型：`type(x)`，例如 `print(type(1))` → `<class 'int'>`。

### 2. 字符串常用操作

```python
s = "  Hello Python  "
len(s)                 # 16，长度（JS: s.length）
s.strip()              # 去掉首尾空格
s.strip().lower()      # 小写（JS: toLowerCase）
s.strip().upper()      # 大写（JS: toUpperCase）
"a-b-c".replace("-", "+")

word = "Python"
word[0]      # 'P'
word[0:3]    # 'Pyt'  ← 切片，左闭右开（JS: word.slice(0, 3)）
word[-1]     # 'n'    ← 负数索引，从末尾数（JS 没有）
```

### 3. f-string 格式化

```python
bmi = 22.857142857
print(f"{bmi}")       # 22.857142857
print(f"{bmi:.2f}")   # 22.86  ← 保留 2 位小数（≈ JS 的 bmi.toFixed(2)）
```

### 4. input() 与类型转换（重点！）

```python
weight = float(input("请输入体重(kg)："))
```

- `input("提示")`：在终端显示提示，等用户输入回车，**返回值永远是 `str`**
- 如果直接拿 `"70"` 去算数，会报错或得到错误结果 —— 所以必须转换：

```python
int("123")     # → 123
float("1.75")  # → 1.75
str(123)       # → "123"
int(3.99)      # → 3（直接截断，不是四舍五入）
int("abc")     # 报错 ValueError（不是合法数字）
```

> 对照 JS：JS 的 `Number("123")` / `parseFloat("1.75")` / `String(123)` / `parseInt("123")`。

### 5. 运算符小坑

```python
10 / 2    # 5.0  ← 除法永远返回 float（和 JS 一样）
10 // 3   # 3    ← 整除（JS 没有）
10 % 3    # 1    ← 取余（同 JS）
2 ** 3    # 8    ← 幂运算（同 JS）
```

---

## 三、演示代码运行结果（types_demo.py）

```
<class 'str'> <class 'int'> <class 'float'> <class 'bool'> <class 'NoneType'>
16
'Hello Python'
hello python
HELLO PYTHON
a+b+c
P
Pyt
n
22.857142857
22.86
124
1.75
123岁
3
5.0
3
1
8
```

---

## 四、今日练习：BMI 计算器（`day02/bmi.py`）

**公式**：BMI = 体重(kg) / 身高(m) ** 2

**判断标准（中国成人）**：

| BMI 范围 | 体型 |
|---|---|
| BMI < 18.5 | 偏瘦 |
| 18.5 <= BMI < 24 | 正常 |
| 24 <= BMI < 28 | 超重 |
| BMI >= 28 | 肥胖 |

**需要补全的 5 个 TODO**：
1. 用 `float(input(...))` 读取体重
2. 用 `float(input(...))` 读取身高
3. 计算 BMI
4. 用 `if / elif / else` 判断体型（`elif` = JS 的 `else if`）
5. 输出结果，BMI 保留 2 位小数（`{bmi:.2f}`）

**预期运行效果**（输入 70 和 1.75）：

```
请输入体重(kg)：70
请输入身高(m)：1.75
你的 BMI 是 22.86，体型：正常
```

**自测用例**：
- 体重 70、身高 1.75 → BMI 22.86，正常
- 体重 50、身高 1.75 → BMI 16.33，偏瘦
- 体重 80、身高 1.75 → BMI 26.12，超重
- 体重 95、身高 1.75 → BMI 31.02，肥胖

**完成情况**（✅ 2026-12-16 验收通过）：
- [x] TODO 1~5 补全
- [x] 4 组自测用例输出正确
- [ ] 额外：把 `types_demo.py` 里的 `:.2f` 改成 `:.3f` 试试；把 `int("abc")` 跑一下，记录报错信息

完成后的核心代码：

```python
weight = float(input("请输入体重(kg)："))
height = float(input("请输入身高(m)："))

bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "偏瘦"
elif bmi < 24:
    category = "正常"
elif bmi < 28:
    category = "超重"
else:
    category = "肥胖"

print(f"你的 BMI 是 {bmi:.2f}，体型：{category}")
```

4 组自测结果（全部通过）：

| 体重 | 身高 | 输出 BMI | 体型 |
|---|---|---|---|
| 70 | 1.75 | 22.86 | 正常 |
| 50 | 1.75 | 16.33 | 偏瘦 |
| 80 | 1.75 | 26.12 | 超重 |
| 95 | 1.75 | 31.02 | 肥胖 |

验收点评：
- `weight / (height ** 2)` 写法正确（乘方优先级高于除法，括号更清晰）
- `elif` 链利用了「前面的条件都不满足才会走到下一分支」，因此 `elif bmi < 24` 等价于 `18.5 <= bmi < 24`，写法很 Pythonic
- 格式化输出 `{bmi:.2f}` 正确

---

## 五、验收标准

- [x] 能说出 Python 的 `int` / `float` / `str` / `bool` / `None` 与 JS 类型的对应关系
- [x] 能解释为什么 `input()` 之后要做 `float()` 转换
- [x] `uv run day02/bmi.py` 通过至少 2 组自测用例

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

-

---

## 七、明日预告：Day 3 · 容器与推导式

- list / dict / tuple / set
- 索引、切片、增删改查
- 列表推导式、字典推导式
- 验收产出：用 dict 存学生成绩并输出统计（平均分 / 最高分 / 排序）
