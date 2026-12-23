"""
Day 9 加练：异步 asyncio（共 8 题）

运行方式（在 python-basics 目录下）：
    uv run day09/extra_practice.py

把每个 TODO 补全，再运行查看 [OK] / [X]。
卡住就看每题下面的「提示」，或者翻 async_demo.py 对应段落。
"""

import asyncio
import time


def check(label, actual, expected):
    """自动检查：actual 和 expected 相等就打印 [OK]，否则打印 [X] 和期望/实际值"""
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


# ══════════════ 题 1（热身）：第一个协程 ══════════════
print("── 题 1：第一个协程 ──")


async def hello():
    # TODO 1：返回 "hello async"
    return None


check("1.1 hello 返回", asyncio.run(hello()), "hello async")


# ══════════════ 题 2（热身）：await 等待 ══════════════
print("── 题 2：await 等待 ──")


async def delayed_value(value, delay):
    # TODO 2：先 await asyncio.sleep(delay)，再返回 value
    return None


start = time.perf_counter()
q2 = asyncio.run(delayed_value(42, 0.1))
elapsed = time.perf_counter() - start
check("2.1 返回 42", q2, 42)
check("2.2 确实等待了（>= 0.08s）", elapsed >= 0.08, True)


# ══════════════ 题 3（基础）：gather 并发 ══════════════
print("── 题 3：gather 并发 ──")


async def square(n):
    await asyncio.sleep(0.05)
    return n * n


async def squares_all(nums):
    # TODO 3：用 asyncio.gather 并发调用 square，返回结果列表
    # 提示：return list(await asyncio.gather(*(square(n) for n in nums)))
    return []


check("3.1 并发求平方", asyncio.run(squares_all([1, 2, 3, 4])), [1, 4, 9, 16])


# ══════════════ 题 4（基础）：超时控制 ══════════════
print("── 题 4：超时控制 ──")


async def with_timeout(seconds):
    """
    用 asyncio.wait_for 等待 asyncio.sleep(seconds)，超时时间设为 0.1 秒：
      - 0.1 秒内完成 → 返回 "ok"
      - 超时        → 返回 "timeout"
    提示：
        try:
            await asyncio.wait_for(asyncio.sleep(seconds), timeout=0.1)
            return "ok"
        except TimeoutError:
            return "timeout"
    """
    # TODO 4：实现
    return None


check("4.1 未超时", asyncio.run(with_timeout(0.01)), "ok")
check("4.2 超时", asyncio.run(with_timeout(1)), "timeout")


# ══════════════ 题 5（中等）：create_task ══════════════
print("── 题 5：create_task ──")


async def worker(n):
    await asyncio.sleep(0.05)
    return n * 10


async def run_tasks():
    """
    用 asyncio.create_task 启动 3 个任务：worker(1)、worker(2)、worker(3)，
    等待它们全部完成并返回结果列表（顺序与启动顺序一致）
    提示：
        tasks = [asyncio.create_task(worker(i)) for i in (1, 2, 3)]
        return [await t for t in tasks]
    """
    # TODO 5
    return []


start = time.perf_counter()
q5 = asyncio.run(run_tasks())
elapsed = time.perf_counter() - start
check("5.1 结果正确", q5, [10, 20, 30])
check("5.2 是并发执行（< 0.14s）", q5 == [10, 20, 30] and elapsed < 0.14, True)


# ══════════════ 题 6（中等）：gather 返回异常不中断 ══════════════
print("── 题 6：gather 返回异常 ──")


async def maybe_fail(n):
    if n == 0:
        raise ValueError("不能除以 0")
    return 10 / n


async def safe_gather():
    """
    用 asyncio.gather(..., return_exceptions=True) 并发调用 maybe_fail(2)、maybe_fail(0)、maybe_fail(5)
    返回结果列表：正常项是数值，异常项是异常对象本身（程序不中断）
    提示：return list(await asyncio.gather(maybe_fail(2), maybe_fail(0), maybe_fail(5), return_exceptions=True))
    """
    # TODO 6
    return []


res = asyncio.run(safe_gather())
check("6.1 第 1 项正常", res[0] if len(res) > 0 else None, 5.0)
check("6.2 第 2 项是 ValueError", isinstance(res[1], ValueError) if len(res) > 1 else None, True)
check("6.3 第 3 项正常", res[2] if len(res) > 2 else None, 2.0)


# ══════════════ 题 7（中等）：异步生成器 ══════════════
print("── 题 7：异步生成器 ──")


async def async_range(n):
    """逐个产出 0, 1, ..., n-1（每次产出前 await asyncio.sleep(0.01)）"""
    # TODO 7：for i in range(n): await asyncio.sleep(0.01); yield i
    if False:
        yield 0


async def collect_async_range(n):
    """用 async for 把 async_range(n) 的结果收集成列表（已写好，不用改）"""
    result = []
    async for x in async_range(n):
        result.append(x)
    return result


check("7.1 异步生成器", asyncio.run(collect_async_range(4)), [0, 1, 2, 3])


# ══════════════ 题 8（挑战）：限制并发数（信号量） ══════════════
print("── 题 8：限制并发数（信号量） ──")


async def limited_run(delays, limit):
    """
    并发执行 len(delays) 个任务（第 i 个等待 delays[i] 秒），但同时运行的任务数不超过 limit。
    返回 (结果列表, 最大同时运行数)：结果列表是每个任务的下标 [0, 1, ...]
    提示：用 asyncio.Semaphore(limit) 控制同时进入的数量：
        sem = asyncio.Semaphore(limit)
        active = 0
        max_active = 0
        async def job(i, delay):
            nonlocal active, max_active
            async with sem:
                active += 1
                max_active = max(max_active, active)
                await asyncio.sleep(delay)
                active -= 1
                return i
        results = await asyncio.gather(*(job(i, d) for i, d in enumerate(delays)))
        return list(results), max_active
    """
    # TODO 8
    return [], None


results, max_active = asyncio.run(limited_run([0.1, 0.1, 0.1, 0.1], limit=2))
check("8.1 结果完整", results, [0, 1, 2, 3])
check("8.2 最大并发不超过 2", max_active, 2)
