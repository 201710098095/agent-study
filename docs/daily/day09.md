# Day 9：异步 asyncio

- **日期**：2026-12-22
- **所属阶段**：第 2 周 · Python 基础 II
- **今日目标**：掌握 `async/await`、`asyncio.gather` 并发、超时控制；对比 JS Promise
- **验收产出**：并发执行 3 个模拟延迟任务并计时（`python-basics/day09/practice.py`）

---

## 一、今日文件

```
python-basics/day09/
├── async_demo.py        ← 演示代码（看 + 改，运行：uv run day09/async_demo.py）
├── practice.py          ← 今日练习（补全 6 个 TODO，运行：uv run day09/practice.py / --check）
└── extra_practice.py    ← 加练 8 题（运行：uv run day09/extra_practice.py）
```

运行命令（在 `python-basics/` 目录下）：

```bash
uv run day09/async_demo.py
uv run day09/practice.py           # 运行 demo 看效果
uv run day09/practice.py --check   # 自动检查，补全后应全部 [OK]
uv run day09/extra_practice.py
```

> 今天所有代码都不联网、不写文件。涉及计时的输出（耗时 x.xx s）每次运行会略有不同，属于正常现象。

---

## 二、知识点详解

### 1. `async def` / `await`：第一个协程

```python
import asyncio

async def async_task(name: str, delay: float) -> str:
    await asyncio.sleep(delay)     # 非阻塞等待：等待期间事件循环可以跑去执行别的协程
    return f"{name} 完成"

async def main():
    result = await async_task("任务A", 0.3)    # 用 await 等待单个协程
    print(result)                              # 任务A 完成

asyncio.run(main())                # 整个异步程序的入口：启动事件循环
```

- `async def` 定义**协程函数**，调用它返回一个**协程对象**（此时函数体还没执行）
- `await` 等待一个协程完成并拿到返回值；只有 `await` 的地方才会把控制权交还给事件循环
- `asyncio.run(...)` 在程序入口启动事件循环——一般只在最外层写一次
- 和 JS 几乎一样：`async def` ≈ `async function`，`await` ≈ `await`，`asyncio.run()` ≈ 启动事件循环 / 顶层 await

### 2. 串行 vs 并发（重点）

```python
# 串行 await：一个等完再等下一个，总耗时 = 各任务耗时之和（≈ 0.90s）
await async_task("A", 0.3)
await async_task("B", 0.3)
await async_task("C", 0.3)

# 并发：asyncio.gather 同时启动多个协程（≈ JS 的 Promise.all）
results = await asyncio.gather(
    async_task("A", 0.3),
    async_task("B", 0.2),
    async_task("C", 0.1),
)
# results == ['A 完成', 'B 完成', 'C 完成']
# 总耗时 ≈ 0.30s（由最慢的那个决定）
```

- `asyncio.gather(*coros)` 把多个协程一起跑起来，等全部完成返回结果列表
- **结果顺序与传入顺序一致**，不是谁先完成谁在前
- 为什么能并发：事件循环是**单线程**的，某个协程 `await asyncio.sleep()` 时让出控制权，循环就去跑下一个协程；等 IO 好了再回来继续——所以不用开线程也能同时等多个请求
- 适用场景：网络请求（模型 API、HTTP 接口、数据库查询）这种“等待多、计算少”的 IO 密集任务

### 3. `create_task`：先启动，再收集结果

```python
t1 = asyncio.create_task(async_task("任务1", 0.3))
t2 = asyncio.create_task(async_task("任务2", 0.3))
# 此时两个任务已经在后台并发跑了，可以在这里做别的事
print(await t1, await t2)       # 需要结果时再 await
```

- `create_task(coro)` 把协程立刻排进事件循环开始执行，返回一个 `Task`（≈ 已经启动的 Promise）
- `gather` 适合“一起启动、一起收集”；`create_task` 适合“先启动、中间做别的事、后面再收结果”

### 4. 超时控制

```python
try:
    await asyncio.wait_for(slow_api(), timeout=0.3)    # 超过 0.3s 就取消并抛 TimeoutError
except TimeoutError:              # asyncio.TimeoutError 就是 TimeoutError 的别名
    print("超时了")

# Python 3.11+ 也可以这样写（更现代的上下文管理器写法）：
try:
    async with asyncio.timeout(0.3):
        await slow_api()
except TimeoutError:
    print("超时了")
```

- 超时会**取消**被等待的协程（不会让它在后台继续跑完）
- 对照 JS：`asyncio.wait_for` ≈ `Promise.race([任务, 超时 reject])` / `AbortSignal.timeout`
- 模型 API 调用、工具调用都要设超时，避免一个请求卡死整个流程（第 6 周 D29 客户端封装会用到）

### 5. 异步生成器 `async for`（流式输出的雏形）

```python
async def token_stream():
    for token in ["你", "好", "，", "世界"]:
        await asyncio.sleep(0.1)      # 模拟每个 token 从网络到达的间隔
        yield token

async def main():
    async for token in token_stream():   # async for 消费异步生成器
        print(token, end="", flush=True)
```

- 在普通生成器（Day 8）基础上加了 `async`：产出前可以 `await`
- **LLM 的流式输出就是这个模式**：模型每生成一段 token 就 `yield` 一次，前端拿到一段显示一段
- 异步生成器只能用 `async for` 遍历，不能用于普通 `for`

### 6. 常见坑：协程里调用同步阻塞代码

```python
async def blocking_task(name: str) -> str:
    time.sleep(0.3)        # ❌ 同步阻塞：卡住整个事件循环，其他协程全都动不了
    return name

await asyncio.gather(blocking_task("A"), blocking_task("B"))   # 耗时 ≈ 0.60s，没有并发效果！
```

- 事件循环是单线程：只有执行到 `await` 才能切换协程
- 在协程里写 `time.sleep`、同步 HTTP 请求、同步 SDK 调用，会把整个事件循环卡住
- 正确做法：用异步版本（`asyncio.sleep`、异步 HTTP 库、异步 SDK），或者用 `asyncio.to_thread(同步函数, ...)` 丢到线程池执行

### 7. 与 JS 对照表

| 概念 | Python asyncio | JS |
|---|---|---|
| 异步函数 | `async def f():` | `async function f() {}` |
| 等待 | `await coro` | `await promise` |
| 休眠 | `await asyncio.sleep(0.3)` | `await new Promise(r => setTimeout(r, 300))` |
| 并发收集 | `await asyncio.gather(a(), b())` | `await Promise.all([a(), b()])` |
| 后台启动 | `asyncio.create_task(a())` | 已启动的 Promise |
| 超时 | `asyncio.wait_for(coro, timeout)` | `Promise.race` + 超时 reject |
| 入口 | `asyncio.run(main())` | 顶层 `await` / 事件循环 |

> 为什么 Agent 开发要学：模型 API 并发调用（多个请求同时发）、流式输出消费、工具调用超时、第 5 周的 FastAPI 也是异步的。

---

## 三、演示代码运行结果（async_demo.py）

```
任务A 完成
串行耗时：0.93s
['A 完成', 'B 完成', 'C 完成']
并发耗时：0.31s
两个任务已在后台并发运行，先做点别的...
任务1 完成 任务2 完成
超时了：0.3s 内没完成，请求被取消
超时了（asyncio.timeout 上下文管理器）
你好，世界
你好，世界
用 time.sleep 的两个并发任务耗时：0.60s
```

> 耗时数字每次运行会略有不同。

---

## 四、今日练习：异步并发任务（`day09/practice.py`）

`run_demo()` 和 `--check` 自动检查已经写好，**需要补全 6 个 TODO**：

1. `async def fetch(name, delay)`：`await asyncio.sleep(delay)` 后返回 `f"{name} 的数据"`
2. `async def fetch_all_serial(jobs)`：**串行**执行，按顺序逐个 `await fetch(name, delay)`，返回结果列表
3. `async def fetch_all_concurrent(jobs)`：**并发**执行，用 `asyncio.gather` 同时启动所有 `fetch`，返回结果列表（顺序与 jobs 一致）
4. `async def fetch_with_timeout(name, delay, timeout)`：用 `asyncio.wait_for(fetch(...), timeout=timeout)`；超时返回 `f"{name} 超时"`
5. `async def timed_concurrent(jobs)`：并发执行并计时，返回 `(results, elapsed)`（`elapsed` 用 `time.perf_counter()` 算）
6. `async def collect_stream(tokens, interval=0.05)`：用 `async for` 消费已写好的 `token_stream`，把 token 拼成字符串返回

**预期运行效果**（补全后）：

```
$ uv run day09/practice.py
── 1. 并发执行 3 个模拟任务（验收产出）──
结果： ['用户 的数据', '订单 的数据', '商品 的数据']
并发总耗时：0.30s（3 个任务延迟 0.3/0.2/0.1，并发应约 0.30s）
── 2. 串行执行对比 ──
结果： ['用户 的数据', '订单 的数据', '商品 的数据']
串行总耗时：0.63s（应约 0.60s）
── 3. 超时控制 ──
超时前完成： 用户 的数据
超时： 慢接口 超时
── 4. async for 流式消费 ──
拼起来： 你好，世界
```

```bash
$ uv run day09/practice.py --check
[OK] 1.1 fetch 返回结果
...（共 11 项，补全后应全部 [OK]）
```

**加练**（`extra_practice.py`，8 题）：第一个协程 / `await` 等待 / `gather` 并发求平方 / 超时控制 `wait_for` / `create_task` 并发 / `gather(return_exceptions=True)` 异常不中断 / 异步生成器 `async_range` / 信号量 `Semaphore` 限制并发数

---

## 五、验收标准

- [ ] 会写 `async def` 协程函数，会用 `await` 和 `asyncio.run()`
- [ ] 能说清串行 `await` 和 `asyncio.gather` 并发的区别，会用计时对比验证
- [ ] 会用 `create_task` 先启动任务、后收集结果
- [ ] 会用 `asyncio.wait_for` / `asyncio.timeout` 做超时控制，知道超时会取消协程
- [ ] 会用 `async for` 消费异步生成器，知道它能用于流式输出
- [ ] 知道在协程里写 `time.sleep` 这类同步阻塞代码会卡住事件循环
- [ ] `uv run day09/practice.py` 输出与预期一致，`uv run day09/practice.py --check` 全部 `[OK]`
- [ ] `uv run day09/extra_practice.py` 全部 `[OK]`

---

## 六、今日问题与收获（个人笔记）

> 记录今天遇到的报错、卡点、心得

---

## 七、明日预告：Day 10 · Pydantic + 综合

- `BaseModel`、字段校验、导出 JSON
- 综合复习本周（文件/JSON/异常、类与数据模型、生成器/装饰器、asyncio）
- 验收产出：命令行「模拟 API 对话」小脚本（含校验）
