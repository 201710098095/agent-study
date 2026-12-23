"""
Day 10 练习：命令行「模拟 API 对话」小脚本（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day10/mini_chat.py send 你好
    uv run day10/mini_chat.py history
    uv run day10/mini_chat.py clear
    uv run day10/mini_chat.py validate '{"role": "user", "content": "你好"}'

综合复习本周：Pydantic 校验（D10）+ JSON 持久化（D6）+ 异常处理 + 会话模型（D7）+ 计时装饰器（D8）。
数据保存到同目录下的 chat_history.json（JSON 数组）。
补全前运行不会崩溃，但 send 会提示 TODO 尚未实现、history 为空。
"""

import json
import sys
import time
from functools import wraps
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

# 数据文件固定放在本脚本同级目录（不依赖你在哪个目录运行命令）
DATA_FILE = Path(__file__).resolve().parent / "chat_history.json"


class ChatError(Exception):
    """自定义异常：业务错误时抛出"""


# ══════════════ TODO 1：Message 模型 ══════════════
class Message(BaseModel):
    """
    一条聊天消息（用 Pydantic 做运行时校验）：
      role: 只能是 "system" / "user" / "assistant"（用 Literal 限制）
      content: str，不能是空字符串（Field(min_length=1)）
    提示：把下面的占位字段改成：
        role: Literal["system", "user", "assistant"]
        content: str = Field(min_length=1)
    """

    # TODO 1：改掉占位字段
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1)


# ══════════════ TODO 2：API 响应的数据模型 ══════════════
class Usage(BaseModel):
    """token 用量：三个字段都是非负整数（int + Field(ge=0)）"""

    # TODO 2：补全 prompt_tokens / completion_tokens / total_tokens
    prompt_tokens: int = Field(ge=0)
    completion_tokens: int = Field(ge=0)
    total_tokens: int = Field(ge=0)


class ChatResponse(BaseModel):
    """模拟 API 的响应：reply 字符串 + usage（嵌套的 Usage 模型）"""

    # TODO 2：补全 reply: str 和 usage: Usage
    reply: str
    usage: Usage


# ───────────── 计时装饰器（Day 8 复习：已写好，不用改） ─────────────
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timer] {func.__name__} 耗时 {elapsed:.4f}s")
        return result
    return wrapper


# ───────────── 模拟 API（已写好，不用改） ─────────────
@timer
def mock_api_call(messages: list[dict]) -> dict:
    """
    模拟 LLM API 调用（不联网）：
      输入 messages（[{"role": ..., "content": ...}, ...]）
      返回 {"reply": ..., "usage": {...}}，结构贴近真实 API 的响应
    """
    time.sleep(0.1)                          # 模拟网络延迟
    last = messages[-1]["content"]
    reply = f"模拟回复：{last}"
    prompt_tokens = sum(len(m["content"]) for m in messages)
    completion_tokens = len(reply)
    return {
        "reply": reply,
        "usage": {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": prompt_tokens + completion_tokens,
        },
    }


# ══════════════ TODO 3：读取历史 ══════════════
def load_history() -> list[Message]:
    """
    读取 DATA_FILE，返回 list[Message]：
      - 文件不存在（FileNotFoundError）→ 返回 []
      - 内容损坏（json.JSONDecodeError）→ 打印 "chat_history.json 内容损坏，已按空历史处理" 并返回 []
      - 正常 → 每条 dict 用 Message.model_validate(item) 校验后返回
    提示（参考 Day 6 的 load_todos）：
        with open(DATA_FILE, encoding="utf-8") as f:
            data = json.load(f)
        return [Message.model_validate(item) for item in data]
    """
    # TODO 3：实现
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            data = json.load(f)
        return [Message.model_validate(item) for item in data]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("chat_history.json 内容损坏，已按空历史处理")
        return []
    return []


# ══════════════ TODO 4：保存历史 ══════════════
def save_history(messages: list[Message]) -> None:
    """
    把 list[Message] 写入 DATA_FILE（JSON 数组，ensure_ascii=False, indent=2）
    提示：
        data = [m.model_dump() for m in messages]     # Message → dict
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    """
    # TODO 4：实现
    data = [m.model_dump() for m in messages]
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ══════════════ TODO 5：发送消息 ══════════════
def send_message(text: str) -> ChatResponse:
    """
    发送一条用户消息并获取模拟回复：
      1) history = load_history()
      2) user_msg = Message(role="user", content=text)     ← 空文本会抛 ValidationError
      3) raw = mock_api_call([m.model_dump() for m in history + [user_msg]])
      4) response = ChatResponse.model_validate(raw)       ← 用 Pydantic 校验 API 响应
      5) 把 user_msg 和 Message(role="assistant", content=response.reply) 追加进 history
      6) save_history(history)
      7) return response
    """
    # TODO 5：实现（补全时删掉下面这行 raise）
    history = load_history()
    user_msg = Message(role="user", content=text)
    raw = mock_api_call([m.model_dump() for m in history + [user_msg]])
    response = ChatResponse.model_validate(raw)
    history.append(user_msg)
    history.append(Message(role="assistant", content=response.reply))
    save_history(history)
    return response

# ══════════════ TODO 6：打印历史 ══════════════
def print_history(messages: list[Message]) -> None:
    """
    空列表 → 打印 "（暂无消息，用 send 发送一条吧）"
    否则从 1 开始编号逐条打印："{序号}. [{role}] {content}"
    例：1. [user] 你好
    """
    # TODO 6：实现
    if not messages:
        print("（暂无消息，用 send 发送一条吧）")
    else:
        for i, msg in enumerate(messages, start=1):
            print(f"{i}. [{msg.role}] {msg.content}")
    pass


# ───────────── 命令解析（已写好，不用改） ─────────────
def main():
    args = sys.argv[1:]
    if not args or args[0] == "history":
        print_history(load_history())
    elif args[0] == "send":
        if len(args) < 2:
            print("用法：uv run day10/mini_chat.py send <内容>")
            return
        try:
            response = send_message(" ".join(args[1:]))
        except ValidationError as e:
            print(f"操作失败：{e.errors()[0]['msg']}")
        except ChatError as e:
            print(f"操作失败：{e}")
        else:
            print(f"助手> {response.reply}")
            u = response.usage
            print(f"tokens：prompt={u.prompt_tokens} completion={u.completion_tokens} total={u.total_tokens}")
    elif args[0] == "clear":
        save_history([])
        print("会话已清空")
    elif args[0] == "validate":
        if len(args) < 2:
            print("用法：uv run day10/mini_chat.py validate '<JSON>'")
            return
        try:
            msg = Message.model_validate_json(args[1])
        except ValidationError as e:
            print("校验失败：")
            for err in e.errors():
                location = ".".join(str(x) for x in err["loc"])
                print(f"  - {location}: {err['msg']}")
        else:
            print(f"校验通过：{msg.model_dump()}")
    else:
        print("未知命令。支持：send <内容> / history / clear / validate <JSON>")


if __name__ == "__main__":
    main()
