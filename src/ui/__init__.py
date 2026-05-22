"""UI 层:本地控制台表现层。

负责接收管理员输入、展示输出、维护交互循环。
不直接维护业务状态，通过 Runtime 层接口调度。
"""

from .console import run_console

__all__ = ["run_console"]
