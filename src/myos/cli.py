"""
CLI 入口 —— 「入口层」。

职责:跟用户交互(读输入、显示输出),把活儿转交给平台无关的 Agent 核心。
注意这里有多薄:真正的逻辑都在 agent.py。这正是 Hermes「平台无关核心」的好处 ——
以后想加 Telegram 入口,只要再写一个这样的薄入口,复用同一个 Agent。
"""

from __future__ import annotations

from dotenv import load_dotenv

# 关键:import tools 包会触发所有工具的 @register 自注册。
# 必须在创建 Agent 之前完成(此时工具表才是满的)。
from . import tools  # noqa: F401
from .agent import Agent


def _print_tool(name: str, args: dict) -> None:
    """把每个工具调用打印给用户看(可观测执行)。"""
    arg_str = ", ".join(f"{k}={v!r}" for k, v in args.items())
    if len(arg_str) > 100:
        arg_str = arg_str[:100] + "…"
    print(f"  \033[90m⚙ {name}({arg_str})\033[0m")


def main() -> None:
    load_dotenv()  # 读取 .env

    try:
        agent = Agent()
    except RuntimeError as e:
        print(f"启动失败:{e}")
        return

    print("myos v1 —— 最小 agent loop。输入消息开始对话,Ctrl+C 退出。\n")

    while True:
        try:
            user_input = input("\033[1m你 ›\033[0m ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见。")
            break

        if not user_input:
            continue

        try:
            reply = agent.run(user_input, on_tool=_print_tool)
            print(f"\n\033[36mmyos ›\033[0m {reply}\n")
        except KeyboardInterrupt:
            # v1 的「可中断」雏形:Ctrl+C 打断当前这轮,回到提示符
            print("\n(已中断)\n")
        except Exception as e:
            print(f"\n出错了:{e}\n")


if __name__ == "__main__":
    main()
