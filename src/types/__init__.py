"""Types 层:核心数据类型定义，六层依赖的根。

本层不依赖项目内其他层，只定义跨层边界的数据结构。
"""

from .command import CommandDef, CommandSet
from .error import ErrorInfo
from .session import SessionRecord

__all__ = ["CommandDef", "CommandSet", "ErrorInfo", "SessionRecord"]
