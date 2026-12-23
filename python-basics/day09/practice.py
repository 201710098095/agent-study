"""
Day 9 练习：异步并发任务（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day09/practice.py          # 运行 demo，查看效果
    uv run day09/practice.py --check  # 自动检查，补全后应全部 [OK]

验收产出：并发执行 3 个模拟延迟任务并计时。
补全前运行不会崩溃，但任务没有真正执行。
"""

import asyncio
import sys
import time

# 模拟的 3 个「接口请求」：名称 + 延迟秒数
JOBS = [("用户", 0.3), ("订单", 0.2), ("商品", 0.1)]


# ══════════════ TODO 1：模拟一次请求 ══════════════
async def fetch(name, delay):
    """
    模拟一次网络请求：等待 delay 秒后返回 f"{name} 的数据"
    要求：用 await asyncio.sleep(delay) 模拟 IO 等待（不要用 time.sleep）
    """
    # TODO 1：实现
    await asyncio.sleep(delay)
    return f"{name} 的数据"


# ══════════════ TODO 2：串行执行 ══════════════
async def fetch_all_serial(jobs):
    """
    串行执行：按顺序一个一个 await fetch(name, delay)，返回结果列表
    例：jobs=[("A", 0.1), ("B", 0.1)] → ["A 的数据", "B 的数据"]
    """
    # TODO 2：实现
    results = []
    for name, delay in jobs:
        result = await fetch(name, delay)
        results.append(result)
    return results


# ══════════════ TODO 3：并发执行 ══════════════
async def fetch_all_concurrent(jobs):
    """
    并发执行：用 asyncio.gather 同时启动所有 fetch，返回结果列表
    结果顺序应与 jobs 顺序一致
    提示：
        coros = [fetch(name, delay) for name, delay in jobs]   # 协程对象列表
        return list(await asyncio.gather(*coros))
    """
    # TODO 3：实现
    coros = [fetch(name, delay) for name, delay in jobs]
    return list(await asyncio.gather(*coros))


# ══════════════ TODO 4：带超时的请求 ══════════════
async def fetch_with_timeout(name, delay, timeout):
    """
    带超时的请求：用 asyncio.wait_for(fetch(name, delay), timeout=timeout)
      - 超时前完成 → 返回 fetch 的结果
      - 超时 → 返回 f"{name} 超时"
    提示：
        try:
            return await asyncio.wait_for(fetch(name, delay), timeout=timeout)
        except TimeoutError:
            return f"{name} 超时"
    """
    # TODO 4：实现
    try:
        return await asyncio.wait_for(fetch(name, delay), timeout=timeout)
    except asyncio.TimeoutError:
        return f"{name} 超时"


# ══════════════ TODO 5：并发 + 计时 ══════════════
async def timed_concurrent(jobs):
    """
    并发执行 jobs 并用 time.perf_counter() 计时，返回 (results, elapsed)
      results：fetch_all_concurrent(jobs) 的结果列表
      elapsed：总耗时（秒）
    提示：
        start = time.perf_counter()
        results = await fetch_all_concurrent(jobs)
        elapsed = time.perf_counter() - start
        return results, elapsed
    """
    # TODO 5：实现
    start = time.perf_counter()
    results = await fetch_all_concurrent(jobs)
    elapsed = time.perf_counter() - start
    return results, elapsed


# ══════════════ TODO 6：异步生成器消费（async for） ══════════════
async def token_stream(tokens, interval=0.05):
    """异步生成器：每隔 interval 秒产出一个 token（已写好，不用改）"""
    for token in tokens:
        await asyncio.sleep(interval)
        yield token


async def collect_stream(tokens, interval=0.05):
    """
    用 async for 消费 token_stream，把收到的 token 拼成一个字符串返回
    例：collect_stream(["你", "好"]) → "你好"
    提示：
        pieces = []
        async for token in token_stream(tokens, interval):
            pieces.append(token)
        return "".join(pieces)
    """
    # TODO 6：实现
    pieces = []
    async for token in token_stream(tokens, interval):
        pieces.append(token)
    return "".join(pieces)


# ───────────── demo & 自动检查（已写好，不用改） ─────────────
def run_demo():
    print("── 1. 并发执行 3 个模拟任务（验收产出）──")
    results, elapsed = asyncio.run(timed_concurrent(JOBS))
    print("结果：", results)
    print(f"并发总耗时：{elapsed:.2f}s（3 个任务延迟 0.3/0.2/0.1，并发应约 0.30s）")

    print("── 2. 串行执行对比 ──")
    start = time.perf_counter()
    serial_results = asyncio.run(fetch_all_serial(JOBS))
    serial_elapsed = time.perf_counter() - start
    print("结果：", serial_results)
    print(f"串行总耗时：{serial_elapsed:.2f}s（应约 0.60s）")

    print("── 3. 超时控制 ──")
    r1 = asyncio.run(fetch_with_timeout("用户", 0.1, timeout=0.5))
    r2 = asyncio.run(fetch_with_timeout("慢接口", 1.0, timeout=0.2))
    print("超时前完成：", r1)      # 用户 的数据
    print("超时：", r2)            # 慢接口 超时

    print("── 4. async for 流式消费 ──")
    text = asyncio.run(collect_stream(["你", "好", "，", "世界"]))
    print("拼起来：", text)        # 你好，世界


def check(label, actual, expected):
    if actual == expected:
        print(f"[OK] {label}")
    else:
        print(f"[X] {label}：期望 {expected!r}，实际 {actual!r}")


def run_check():
    # TODO 1
    check("1.1 fetch 返回结果", asyncio.run(fetch("用户", 0.05)), "用户 的数据")
    start = time.perf_counter()
    asyncio.run(fetch("用户", 0.1))
    check("1.2 fetch 确实等待了（>= 0.08s）", time.perf_counter() - start >= 0.08, True)

    # TODO 2
    start = time.perf_counter()
    serial = asyncio.run(fetch_all_serial([("A", 0.1), ("B", 0.1), ("C", 0.1)]))
    serial_time = time.perf_counter() - start
    check("2.1 串行结果", serial, ["A 的数据", "B 的数据", "C 的数据"])
    check("2.2 串行耗时应 >= 0.28s", serial_time >= 0.28, True)

    # TODO 3
    start = time.perf_counter()
    concurrent = asyncio.run(fetch_all_concurrent([("A", 0.1), ("B", 0.1), ("C", 0.1)]))
    concurrent_time = time.perf_counter() - start
    check("3.1 并发结果顺序正确", concurrent, ["A 的数据", "B 的数据", "C 的数据"])
    check(
        "3.2 并发耗时应 < 0.25s（确实并发了）",
        concurrent == ["A 的数据", "B 的数据", "C 的数据"] and concurrent_time < 0.25,
        True,
    )

    # TODO 4
    check("4.1 超时前完成", asyncio.run(fetch_with_timeout("A", 0.05, timeout=1.0)), "A 的数据")
    check("4.2 超时返回提示", asyncio.run(fetch_with_timeout("慢接口", 1.0, timeout=0.1)), "慢接口 超时")

    # TODO 5
    results, elapsed = asyncio.run(timed_concurrent([("A", 0.1), ("B", 0.1)]))
    check("5.1 返回结果", results, ["A 的数据", "B 的数据"])
    check(
        "5.2 返回耗时且并发 < 0.25s",
        isinstance(elapsed, float) and 0.08 <= elapsed < 0.25,
        True,
    )

    # TODO 6
    check("6.1 流式拼接结果", asyncio.run(collect_stream(["你", "好"])), "你好")


if __name__ == "__main__":
    if "--check" in sys.argv:
        run_check()
    else:
        run_demo()
