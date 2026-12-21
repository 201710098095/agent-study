"""
Day 7 练习：用 dataclass 建模聊天消息 + 会话类（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day07/chat.py          # 交互式对话（模拟回复，不调用真实模型）
    uv run day07/chat.py --demo   # 自动跑一段固定对话，方便验收

说明：这里不联网、不调用模型，助手回复是本地的模拟文本；
第 3 周（D11 起）你会把这套数据结构接到真正的模型 API 上。
补全前运行不会崩溃，但历史和统计没有实际内容。
"""

import sys
from dataclasses import dataclass

# 合法的消息角色（≈ OpenAI 消息协议的三种 role）
VALID_ROLES = ("system", "user", "assistant")


class ChatError(Exception):
    """自定义异常：非法角色等业务错误时抛出"""


# ══════════════ Message 数据类（字段已写好，补全两个方法） ══════════════
@dataclass
class Message:
    """
    一条聊天消息（dataclass 已自动生成 __init__ / __repr__ / __eq__）
      role: 角色，只能是 "system" / "user" / "assistant"
      content: 消息内容
    """
    role: str
    content: str

    # ══════════════ TODO 1：转成 dict ══════════════
    def to_dict(self) -> dict:
        """
        TODO 1：转成模型 API 需要的格式，返回：
            {"role": self.role, "content": self.content}
        """
        return {"role": self.role, "content": self.content}

    # ══════════════ TODO 2：打印格式 ══════════════
    def __str__(self) -> str:
        """
        TODO 2：返回打印格式：[角色] 内容
        例：Message("user", "你好") → "[user] 你好"
        """
        return f"[{self.role}] {self.content}"


# ══════════════ Conversation 会话类 ══════════════
class Conversation:
    """
    一次会话：管理按顺序排列的消息列表
    """

    def __init__(self, system_prompt: str | None = None):
        # system prompt 不放在 messages 里，而是在 to_api_messages() 时放到最前面
        self.system_prompt = system_prompt
        self.messages: list[Message] = []

    # ══════════════ TODO 3：添加消息 ══════════════
    def add_message(self, role: str, content: str) -> Message:
        """
        TODO 3：
          1) 校验 role 是否在 VALID_ROLES 里，不在则：
             raise ChatError(f"非法角色：{role}（只支持 {' / '.join(VALID_ROLES)}）")
          2) 创建 Message(role, content) 追加到 self.messages
          3) 返回创建的消息
        """
        if role not in VALID_ROLES:
            raise ChatError(f"非法角色：{role}（只支持 {' / '.join(VALID_ROLES)}）")
        message = Message(role, content)
        self.messages.append(message)
        return message

    # ══════════════ TODO 4：转成发给模型 API 的 messages ══════════════
    def to_api_messages(self) -> list[dict]:
        """
        TODO 4：返回 list[dict]：
          - 如果 self.system_prompt 不为空，最前面放 {"role": "system", "content": self.system_prompt}
          - 后面依次是每条消息的 to_dict()
        例：system_prompt="你是助手"，有一条 user 消息 "你好"
            → [{"role": "system", "content": "你是助手"},
               {"role": "user", "content": "你好"}]
        """
        api_messages = []
        if self.system_prompt:
            api_messages.append({"role": "system", "content": self.system_prompt})
        api_messages.extend([msg.to_dict() for msg in self.messages])
        return api_messages

    # ══════════════ TODO 5：打印会话历史 ══════════════
    def print_history(self) -> None:
        """
        TODO 5：
          - 消息为空 → 打印 "（暂无消息）"
          - 否则从 1 开始编号逐条打印，格式："{序号}. {消息}"
            例：1. [user] 你好
        """
        if not self.messages:
            print("（暂无消息）")
        else:
            for i, msg in enumerate(self.messages, start=1):
                print(f"{i}. {msg}")

    # ══════════════ TODO 6：统计各角色消息数 ══════════════
    def stats(self) -> dict:
        """
        TODO 6：返回统计字典：
            {"total": 总条数, "user": user 条数, "assistant": assistant 条数}
        提示：用 sum(1 for m in self.messages if m.role == "user") 计数
        """
        return {
            "total": len(self.messages),
            "user": sum(1 for m in self.messages if m.role == "user"),
            "assistant": sum(1 for m in self.messages if m.role == "assistant")
        }

    def clear(self) -> None:
        """清空消息（保留 system_prompt，已写好）"""
        self.messages.clear()


# ───────────── 模拟回复 & 命令行入口（已写好，不用改） ─────────────
def simulated_reply(text: str) -> str:
    """本地模拟助手回复（不联网，只为演示会话数据结构）"""
    return f"收到：{text}（这是模拟回复，第 3 周会换成真实模型）"


def run_demo() -> None:
    """自动跑一段固定对话，方便验收"""
    conv = Conversation(system_prompt="你是一个友好的学习助手")
    conv.add_message("user", "你好，我是前端开发")
    conv.add_message("assistant", simulated_reply("你好，我是前端开发"))
    conv.add_message("user", "今天学 dataclass")
    conv.add_message("assistant", simulated_reply("今天学 dataclass"))

    print("── 会话历史 ──")
    conv.print_history()
    print("── 统计 ──")
    print(conv.stats())
    print("── 发给模型 API 的 messages ──")
    for item in conv.to_api_messages():
        print(item)

    print("── 非法角色校验 ──")
    try:
        conv.add_message("robot", "我是谁")
        print("没有拦截非法角色")
    except ChatError as e:
        print(f"操作失败：{e}")


def run_interactive() -> None:
    """交互式对话：输入文字聊天；/history /stats /clear /exit 是命令"""
    conv = Conversation(system_prompt="你是一个友好的学习助手")
    print("简易聊天（模拟回复）。命令：/history 历史，/stats 统计，/clear 清空，/exit 退出")
    while True:
        try:
            text = input("你> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not text:
            continue
        if text == "/exit":
            break
        if text == "/history":
            conv.print_history()
        elif text == "/stats":
            print(conv.stats())
        elif text == "/clear":
            conv.clear()
            print("会话已清空")
        else:
            conv.add_message("user", text)
            reply = simulated_reply(text)
            conv.add_message("assistant", reply)
            print(f"助手> {reply}")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_interactive()
