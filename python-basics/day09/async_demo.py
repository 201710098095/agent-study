"""
Day 9 演示：异步编程 asyncio（对照 JS 的 async/await / Promise）

运行方式（在 python-basics 目录下）：
    uv run day09/async_demo.py

说明：涉及计时的输出（耗时 x.xx s）每次运行会略有不同，属于正常现象。
"""

import asyncio
import time


# ───────────── 1. async def / await：第一个协程 ─────────────
# 同步写法：遇到 IO 等待（网络、磁盘、数据库）就原地干等，一行行顺序执行
def sync_task(name: str, delay: float) -> str:
    time.sleep(delay)            # 阻塞：整个线程停在这里等
    return f"{name} 完成"


# async def 定义「协程函数」，调用它返回一个协程对象；用 await 等待它拿结果
async def async_task(name: str, delay: float) -> str:
    await asyncio.sleep(delay)   # 非阻塞等待：等待期间事件循环可以跑去执行别的协程
    return f"{name} 完成"


async def main():
    # 用 await 等待单个协程；整个异步程序用 asyncio.run() 启动事件循环
    result = await async_task("任务A", 0.3)
    print(result)                # 任务A 完成

    # ───────────── 2. 串行 vs 并发（重点） ─────────────
    # 串行 await：一个等完再等下一个，总耗时 = 各任务耗时之和
    start = time.perf_counter()
    await async_task("A", 0.3)
    await async_task("B", 0.3)
    await async_task("C", 0.3)
    print(f"串行耗时：{time.perf_counter() - start:.2f}s")      # ≈ 0.90s

    # 并发：asyncio.gather 同时启动多个协程（≈ JS 的 Promise.all）
    # 返回结果的顺序与传入顺序一致（不是谁先完成谁在前）
    start = time.perf_counter()
    results = await asyncio.gather(
        async_task("A", 0.3),
        async_task("B", 0.2),
        async_task("C", 0.1),
    )
    print(results)                                              # ['A 完成', 'B 完成', 'C 完成']
    print(f"并发耗时：{time.perf_counter() - start:.2f}s")      # ≈ 0.30s（由最慢的那个决定）

    # ───────────── 3. create_task：先同时启动，需要时再收结果 ─────────────
    t1 = asyncio.create_task(async_task("任务1", 0.3))
    t2 = asyncio.create_task(async_task("任务2", 0.3))
    print("两个任务已在后台并发运行，先做点别的...")
    # ...这里可以干别的事...
    print(await t1, await t2)                                   # 任务1 完成 任务2 完成

    # ───────────── 4. 超时控制 ─────────────
    async def slow_api():
        await asyncio.sleep(2)        # 假设这是一个很慢的接口
        return "慢接口结果"

    try:
        await asyncio.wait_for(slow_api(), timeout=0.3)   # 超过 0.3s 就取消并抛 TimeoutError
    except TimeoutError:              # asyncio.TimeoutError 就是 TimeoutError 的别名
        print("超时了：0.3s 内没完成，请求被取消")

    # Python 3.11+ 也可以这样写（更现代的上下文管理器写法）
    try:
        async with asyncio.timeout(0.3):
            await slow_api()
    except TimeoutError:
        print("超时了（asyncio.timeout 上下文管理器）")

    # ───────────── 5. 异步生成器 async for（流式输出的雏形） ─────────────
    async def token_stream():
        for token in ["你", "好", "，", "世界"]:
            await asyncio.sleep(0.1)      # 模拟每个 token 从网络到达的间隔
            yield token

    pieces = []
    async for token in token_stream():
        pieces.append(token)
        print(token, end="", flush=True)   # 每来一个 token 就处理一个（流式输出）
    print()
    print("".join(pieces))                 # 你好，世界

    # ───────────── 6. 常见坑：在协程里调用同步阻塞的 time.sleep ─────────────
    async def blocking_task(name: str) -> str:
        time.sleep(0.3)               # ❌ 错误示范：同步阻塞会卡住整个事件循环
        return name

    start = time.perf_counter()
    await asyncio.gather(blocking_task("A"), blocking_task("B"))
    print(f"用 time.sleep 的两个并发任务耗时：{time.perf_counter() - start:.2f}s")   # ≈ 0.60s，没有并发效果
    # 结论：协程里做等待要用 asyncio 提供的异步版本（asyncio.sleep / 异步 HTTP 库 / 异步 SDK）


# ───────────── 对照 JS ─────────────
# async def f(): ...          ≈  async function f() { ... }
# await asyncio.sleep(0.3)    ≈  await new Promise(r => setTimeout(r, 300))
# asyncio.gather(a(), b())    ≈  Promise.all([a(), b()])
# asyncio.create_task(a())    ≈  启动一个已经开始的 Promise（不 await 立即拿到 Promise 对象）
# asyncio.run(main())         ≈  启动事件循环（≈ JS 顶层 await / 脚本入口）
# asyncio.wait_for(p, timeout)≈  Promise.race([p, 超时 reject])
# 区别：Python 是单线程协作式，只有执行到 await 时才会切换协程——
#       所以在协程里写同步阻塞代码（time.sleep、同步 HTTP 请求）会卡住所有协程

if __name__ == "__main__":
    asyncio.run(main())
