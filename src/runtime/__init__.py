"""Runtime 层:平台集成、API 暴露与生命周期管理。

依赖 Types、Config、Repo、Service 层，为 UI 层提供可调用的高层接口。
"""

from .bootstrap import setup_logging
from .core import handle_console_input

__all__ = ["handle_console_input", "setup_logging"]
