"""
文件工具:读、写。

每个函数用 @register 自注册到 registry。
注意返回值统一是 str —— 这是要喂回给大模型看的,所以要写得清楚、可读。
出错也返回 str(而不是抛异常),让模型看到错误信息后自己决定下一步怎么办。
"""

from __future__ import annotations

import os

from ..registry import register


@register(
    name="read_file",
    description="读取一个文本文件的完整内容。",
    parameters={
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "要读取的文件路径(相对或绝对)"},
        },
        "required": ["path"],
    },
)
def read_file(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        return f"文件 {path} 的内容:\n{content}"
    except Exception as e:
        return f"读取 {path} 失败:{e}"


@register(
    name="write_file",
    description="把内容写入一个文件(会覆盖原有内容)。父目录不存在会自动创建。",
    parameters={
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "要写入的文件路径"},
            "content": {"type": "string", "description": "要写入的完整内容"},
        },
        "required": ["path", "content"],
    },
)
def write_file(path: str, content: str) -> str:
    try:
        parent = os.path.dirname(os.path.abspath(path))
        os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"已写入 {path}({len(content)} 字符)。"
    except Exception as e:
        return f"写入 {path} 失败:{e}"
