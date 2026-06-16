"""
工具注册表 —— 整个 agent OS 最核心的设计之一。

学自 Hermes 的设计原则「松耦合」:
  每个工具文件在被 import 时,通过 @register 装饰器把自己登记到这里。
  核心代码(agent.py)永远不需要维护一份「工具 import 列表」。
  想加新工具?新建一个文件、写个带 @register 的函数即可,核心零改动。

一个「工具」在这里就是:
  - 一个普通 Python 函数(真正干活的)
  - 一份 JSON Schema(告诉大模型这个工具叫什么、有哪些参数)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class Tool:
    name: str
    description: str
    parameters: dict[str, Any]   # JSON Schema,描述参数
    func: Callable[..., str]     # 实际执行的函数,统一返回 str(喂回给模型)


# 全局注册表:工具名 -> Tool
_REGISTRY: dict[str, Tool] = {}


def register(name: str, description: str, parameters: dict[str, Any]):
    """装饰器:把一个函数登记成工具。

    用法:
        @register(
            name="read_file",
            description="读取一个文件的内容",
            parameters={
                "type": "object",
                "properties": {"path": {"type": "string", "description": "文件路径"}},
                "required": ["path"],
            },
        )
        def read_file(path: str) -> str:
            ...
    """
    def decorator(func: Callable[..., str]) -> Callable[..., str]:
        _REGISTRY[name] = Tool(
            name=name,
            description=description,
            parameters=parameters,
            func=func,
        )
        return func
    return decorator


def all_tools() -> list[Tool]:
    """返回当前已注册的所有工具。"""
    return list(_REGISTRY.values())


def get_tool(name: str) -> Tool | None:
    return _REGISTRY.get(name)


def openai_schema() -> list[dict[str, Any]]:
    """把所有工具转成 OpenAI tool-calling 接口要的格式。"""
    return [
        {
            "type": "function",
            "function": {
                "name": t.name,
                "description": t.description,
                "parameters": t.parameters,
            },
        }
        for t in all_tools()
    ]
