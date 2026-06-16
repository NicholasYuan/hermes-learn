"""
tools 包。

在这里 import 每个工具模块,目的是「触发」它们里面的 @register 装饰器执行,
从而把工具登记进 registry。这是 Hermes「import 时自注册」模式的体现。

(Hermes 更进一步做了自动扫描目录、无需手写 import;v1 我们先手动 import,
 简单直观,等到 v2 讲工具系统时再升级成自动发现。)
"""

from . import files   # noqa: F401  —— import 即注册
from . import shell   # noqa: F401
