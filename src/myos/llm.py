"""
LLM 客户端 —— 把「调用大模型」这件事隔离在一个文件里。

设计原则(学自 Hermes 的「模型无关」):
  agent 的核心逻辑不该关心你用的是 OpenAI 还是别的模型。
  我们用 OpenAI 兼容接口 + 可配置 base_url,所以 OpenAI / OpenRouter / FRIDAY /
  本地 vLLM 都能用,换模型只改 .env,代码不动。
"""

from __future__ import annotations

import os
from typing import Any

from openai import OpenAI


class LLM:
    def __init__(self) -> None:
        api_key = os.environ.get("OPENAI_API_KEY")
        base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.model = os.environ.get("MODEL", "gpt-4o")
        if not api_key:
            raise RuntimeError(
                "缺少 OPENAI_API_KEY。请复制 .env.example 为 .env 并填入你的 key。"
            )
        self.client = OpenAI(api_key=api_key, base_url=base_url)

    def chat(
        self,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
    ):
        """调一次模型,返回 message 对象(可能包含 tool_calls)。"""
        kwargs: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
        }
        if tools:
            kwargs["tools"] = tools
        response = self.client.chat.completions.create(**kwargs)
        return response.choices[0].message
