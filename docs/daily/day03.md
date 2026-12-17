# Day 3：容器与推导式

- **日期**：2026-12-16
- **所属阶段**：第 1 周 · Python 基础 I
- **今日目标**：掌握 list / dict / tuple / set 四种容器及常用操作；会用列表/字典推导式和 `sorted`
- **验收产出**：学生成绩统计程序（`python-basics/day03/grades.py`）

---

## 一、今日文件

```
python-basics/day03/
├── containers_demo.py   ← 演示代码（看 + 改，运行：uv run day03/containers_demo.py）
├── grades.py            ← 今日练习（补全 TODO，运行：uv run day03/grades.py）
└── extra_practice.py    ← 加练 9 题（运行：uv run day03/extra_practice.py）
```

---

## 二、知识点详解

### 1. 四种容器一览（对照 JS）

| Python | 写法 | JS 对照 | 特点 |
|---|---|---|---|
| `list` 列表 | `["a", "b"]` | Array | 有序、可变、可重复 |
| `tuple` 元组 | `(3, 5)` | 只读数组 | 有序、**不可变** |
| `dict` 字典 | `{"name": "张三"}` | Object / Map | 键值对、按 key 取值 |
| `set` 集合 | `{1, 2, 3}` | Set | 无序、**自动去重** |

> ⚠️ 空集合要写 `set()`，因为 `{}` 创建的是空字典。

### 2. list 常用操作

```python
fruits = ["apple", "banana", "cherry"]
fruits[0]            # 'apple'
fruits[-1]           # 'cherry'（负数索引，从末尾数）
fruits[0:2]          # ['apple', 'banana']（切片，左闭右开）
len(fruits)          # 长度（注意是函数 len(x)，不是属性）

fruits.append("date")        # 尾部追加（JS: push）
fruits.insert(0, "avocado")  # 指定位置插入
fruits.remove("banana")      # 按值删除
fruits.pop()                 # 弹出末尾并返回
fruits[0] = "mango"          # 修改
"apple" in fruits            # 判断是否存在（JS: includes）
```

### 3. tuple 元组

```python
point = (3, 5)
x, y = point        # 解包（JS: const [x, y] = point）
# point[0] = 1      # 报错 TypeError：不可修改
```

函数需要一次返回多个值时经常返回元组（Day 4 会用到）。

### 4. dict 字典

```python
student = {"name": "张三", "score": 85}
student["name"]                  # '张三'（键不存在会 KeyError）
student.get("phone")             # None（安全取值）
student.get("phone", "未填写")    # 带默认值
student["score"] = 90            # 改 / 新增键
student["city"] = "上海"
del student["age"]               # 删

student.keys()    # 所有键
student.values()  # 所有值
student.items()   # 键值对

for key, value in student.items():   # 最常用的遍历方式
    print(f"{key} = {value}")
```

### 5. set 集合

```python
set([1, 2, 2, 3])   # {1, 2, 3} 自动去重
a & b   # 交集
a | b   # 并集
a - b   # 差集
```

### 6. 推导式（本课重点，写 Agent 时高频使用）

```python
numbers = [1, 2, 3, 4, 5, 6]
squares = [n ** 2 for n in numbers]           # ≈ numbers.map(n => n ** 2)
evens = [n for n in numbers if n % 2 == 0]    # ≈ numbers.filter(n => n % 2 === 0)
name_len = {name: len(name) for name in ["Tom", "Jerry"]}  # 字典推导式
```

**通俗理解（学习笔记补充）**：

- 推导式的本质 = 把「建空列表 + for 循环 + append」压缩成一行：

  ```python
  # 普通写法
  result = []
  for n in numbers:
      if n % 2 == 0:
          result.append(n ** 2)

  # 压缩为推导式
  result = [n ** 2 for n in numbers if n % 2 == 0]
  ```

- 固定公式（只有两种玩法）：
  - `[n ** 2 for n in numbers]` —— 映射，≈ JS 的 `numbers.map(n => n ** 2)`
  - `[n for n in numbers if n > 2]` —— 筛选，≈ JS 的 `numbers.filter(n => n > 2)`
  - 合体：`[n ** 2 for n in numbers if n > 2]` ≈ JS `numbers.filter(...).map(...)`
- **顺序反直觉**：JS 是「先 filter 再 map」，推导式是「产出写最前、条件写最后」
  —— 读的时候倒着读：「对 numbers 里每个 n（来源），如果是偶数（条件），就产出 n**2（结果）」
- 字典推导式只是「产出」变成了 `键: 值`，结构不变：`{name: len(name) for name in names}`
- 写法建议：**先用普通 for 循环写通，再机械压缩成推导式**（来源 → for 后，条件 → if 后，append 的内容 → 最前）
- 自测例：`[len(w) for w in ["hi", "hello", "ok"] if len(w) > 2]` → `[5]`

### 7. 常用内置函数

```python
sum(numbers)              # 求和
max(numbers), min(numbers)
sorted([3, 1, 2])         # 返回新列表 [1, 2, 3]
sorted(["Tom", "Alice", "Bob"], key=len)   # 按长度排序 → ['Tom', 'Bob', 'Alice']
sorted(d.items(), key=lambda item: item[1], reverse=True)  # 按值降序
```

> `lambda item: item[1]` 是匿名函数，等价于 JS 的 `item => item[1]`，Day 4 会详细讲。
> `reverse=True` 表示降序（从大到小）。

---

## 三、演示代码运行结果（containers_demo.py）

```
apple
cherry
['apple', 'banana']
3
['mango', 'apple', 'cherry']
True
3 5
张三
None
未填写
{'name': '张三', 'score': 90, 'city': '上海'}
dict_keys(['name', 'score', 'city'])
dict_values(['张三', 90, '上海'])
dict_items([('name', '张三'), ('score', 90), ('city', '上海')])
name = 张三
score = 90
city = 上海
{1, 2, 3}
{2, 3}
{1, 2, 3, 4}
{1}
[1, 4, 9, 16, 25, 36]
[2, 4, 6]
{'Tom': 3, 'Jerry': 5}
21
6 1
[1, 2, 3]
['Tom', 'Bob', 'Alice']
```

---

## 四、今日练习：学生成绩统计（`day03/grades.py`）

已给定：

```python
scores = {"张三": 85, "李四": 92, "王五": 78, "赵六": 90, "钱七": 88}
```

**需要补全的 5 个 TODO**：
1. `names`：得到姓名列表（`list(scores.keys())`）
2. `avg`：平均分（`sum(scores.values()) / len(scores)`）
3. `top_name` / `top_score`：遍历 `scores.items()` 找最高分
4. `ranking`：用 `sorted(scores.items(), key=lambda item: item[1], reverse=True)` 按分数降序
5. `excellent`：用列表推导式筛出分数 >= 85 的姓名列表

**预期输出**：

```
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

**完成情况**（✅ 2026-12-17 验收通过）：
- [x] TODO 1~5 补全
- [x] 输出与预期一致
- [x] 加练：`extra_practice.py` 9 题全部 `[OK]`（含挑战题 9 单词计数 Top 2）
- [x] 额外：把 `containers_demo.py` 里的 `evens` 改写为「大于 3 的偶数」并运行（输出 `[4, 6]`）

完成后的核心代码（`day03/grades.py`）：

```python
names = list(scores.keys())
avg = sum(scores.values()) / len(scores)

top_name = max(scores, key=lambda name: scores[name])
top_score = scores[top_name]

ranking = sorted(scores.items(), key=lambda item: item[1], reverse=True)

excellent = [name for name, score in scores.items() if score >= 85]
```

运行结果（与预期一致）：

```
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
- TODO 1/2/4/5 写法标准：`list(scores.keys())`、`sum(...) / len(...)`、`sorted(items, key=lambda item: item[1], reverse=True)`、列表推导式 `[name for name, score in scores.items() if score >= 85]` 全部正确
- TODO 3 用 `max(scores, key=lambda name: scores[name])` 一行拿到最高分姓名（比遍历记录更简洁），属于超纲加分写法；注意它默认取「分数最高的那个键」，与遍历写法结果一致
- 小瑕疵：`score >=85` 少了空格（`score >= 85`），不影响运行，注意代码风格统一
- 加练 9 题全对，尤其第 7 题 `counts[w] = counts.get(w, 0) + 1` 是单词计数 / 词频统计的标准套路，写 Agent 处理数据时很常用

---

## 五、验收标准

- [x] 能说出 list / tuple / dict / set 的区别和各自适用场景
- [x] 能写出列表推导式的「筛选」写法
- [x] 能看懂 `sorted(..., key=lambda item: item[1], reverse=True)` 的含义
- [x] `uv run day03/grades.py` 输出符合预期

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

- 推导式一开始觉得难，后来理解了：它就是「for 循环 + append」的一行压缩版；产出在最前、来源在 for 后、条件在 if 后，倒着读就顺了（详见知识点 6 的补充笔记）
- `max(scores, key=lambda name: scores[name])`：`max` 本身可以传 `key=` 指定「按什么比较」，传字典时比较的是键名，所以要再用 `scores[name]` 取分数来比；等价于 JS 的 `Object.keys(scores).reduce((a, b) => scores[a] > scores[b] ? a : b)`
- `counts[w] = counts.get(w, 0) + 1`：词频统计标准套路——没有就按 0 算再加 1，避免 `KeyError`

---

## 七、明日预告：Day 4 · 流程控制与函数

- 函数、默认参数、`*args` / `**kwargs`
- `lambda` 匿名函数（解释今天的 `key=lambda ...`）
- 作用域
- 验收产出：写 5 个小工具函数并逐个验证
