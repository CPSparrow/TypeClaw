"""Service 层:核心业务规则与决策。

依赖 Types、Config、Repo 层，为 Runtime 提供纯业务逻辑服务。
"""

from .ai_chat import chat_with_ai
from .commands import execute_command, match_command
from .session_manager import SessionManager

__all__ = ["chat_with_ai", "execute_command", "match_command", "SessionManager"]
