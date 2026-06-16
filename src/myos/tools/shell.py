"""
Shell 工具:执行 bash 命令。

⚠️ 教学提示:这个工具直接执行模型给的命令,在真实项目里非常危险
(Hermes 有专门的「危险命令检测 + 用户审批」机制,见其 tools/approval.py)。
v1 为了简单,先做一个朴素版:加超时、捕获输出。后续版本我们会加审批机制。
"""

from __future__ import annotations

import subprocess

from ..registry import register


@register(
    name="run_bash",
    description="在 shell 里执行一条 bash 命令,返回标准输出和标准错误。",
    parameters={
        "type": "object",
        "properties": {
            "command": {"type": "string", "description": "要执行的 bash 命令"},
        },
        "required": ["command"],
    },
)
def run_bash(command: str) -> str:
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=60,
        )
        out = result.stdout.strip()
        err = result.stderr.strip()
        parts = [f"退出码:{result.returncode}"]
        if out:
            parts.append(f"stdout:\n{out}")
        if err:
            parts.append(f"stderr:\n{err}")
        return "\n".join(parts)
    except subprocess.TimeoutExpired:
        return f"命令超时(>60s):{command}"
    except Exception as e:
        return f"执行失败:{e}"
