"""
Agent 核心 —— 整个 OS 的「心脏」。

如果你只读一个文件来理解 agent 是什么,就读这个。

核心洞察:一个 agent 的本质,就是一个「带工具的 while 循环」:

    while True:
        回复 = 模型(对话历史, 可用工具)
        如果 回复里没有要调的工具:
            返回回复给用户,结束本轮
        否则:
            执行模型要求的每个工具
            把工具结果追加进对话历史
            继续循环(让模型看到结果后决定下一步)

Hermes 的 run_agent.py 本质就是这个循环,只是额外处理了:重试、降级、
压缩、回调、可中断、持久化……等工程细节。理解了这里,你就理解了它。

设计原则(学自 Hermes「平台无关的核心」):
  这个 Agent 类不知道自己是被 CLI 调的还是被 Telegram 调的。
  它只认「消息进、消息出」。谁来调用是「入口层」(cli.py)的事。
"""

from __future__ import annotations

import json
from typing import Any, Callable

from .llm import LLM
from .registry import get_tool, openai_schema

SYSTEM_PROMPT = """你是 myos,一个跑在用户终端里的 AI agent。
你可以读写文件、执行 bash 命令来帮用户完成任务。
做事前先简要说明你要做什么。遇到错误时,分析原因再重试,不要重复同样的失败操作。
用中文回复。"""


class Agent:
    def __init__(self) -> None:
        self.llm = LLM()
        # 对话历史。system prompt 放在最前面,整轮对话中保持不变
        # (这就是 Hermes「prompt 稳定性」原则的雏形)。
        self.messages: list[dict[str, Any]] = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]

    def run(
        self,
        user_input: str,
        on_tool: Callable[[str, dict], None] | None = None,
    ) -> str:
        """跑完一整轮对话(可能内部循环调用多次工具),返回最终文字回复。

        on_tool: 一个回调,每次执行工具前调用,用来让入口层(CLI)把工具调用
                 显示给用户看 —— 这是 Hermes「可观测执行」原则:每个工具调用对用户可见。
        """
        self.messages.append({"role": "user", "content": user_input})

        # 这就是那个「带工具的 while 循环」。
        while True:
            message = self.llm.chat(self.messages, tools=openai_schema())

            # 把模型的回复(可能含 tool_calls)记进历史
            self.messages.append(message.model_dump(exclude_none=True))

            tool_calls = message.tool_calls
            if not tool_calls:
                # 模型不想调工具了 = 本轮结束,返回它的文字回复
                return message.content or ""

            # 模型要调一个或多个工具,逐个执行
            for call in tool_calls:
                name = call.function.name
                try:
                    args = json.loads(call.function.arguments or "{}")
                except json.JSONDecodeError:
                    args = {}

                if on_tool:
                    on_tool(name, args)

                tool = get_tool(name)
                if tool is None:
                    result = f"错误:未知工具 {name}"
                else:
                    try:
                        result = tool.func(**args)
                    except Exception as e:
                        result = f"工具 {name} 执行出错:{e}"

                # 把工具结果喂回历史,role=tool,并带上对应的 call id
                self.messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": result,
                })
            # for 结束后,回到 while 顶部:让模型看到工具结果,决定下一步
