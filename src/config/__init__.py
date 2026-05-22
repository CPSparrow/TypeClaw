"""Config 层:应用配置与常量定义。

依赖 Types 层，为上层提供配置入口和命令集合实例。
"""

from .commands import console_command_set, feishu_command_set
from .settings import Settings

__all__ = ["Settings", "console_command_set", "feishu_command_set"]
