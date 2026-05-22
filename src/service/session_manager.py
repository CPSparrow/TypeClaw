"""Service 层:单会话上下文管理。

维护当前唯一活动会话的消息历史、创建时间，
并负责 /usage 统计、/new 清空、以及会话持久化调度。
"""

from datetime import UTC, datetime

from pydantic_ai.messages import ModelMessage, ModelResponse
from src.config.settings import Settings
from src.repo.sessions import save_session
from src.types.session import SessionRecord


def _format_token_count(count: int, decimals: int = 0) -> str:
    """将 token 数值格式化为带单位的人类可读字符串。

    Args:
        count: token 数量。
        decimals: 小数位数，总量显示 1 位、上限显示 0 位。

    Returns:
        格式化字符串，如 "500.0k" 或 "1m"。
    """
    if count >= 1_000_000:
        return f"{count / 1_000_000:.{decimals}f}m"
    if count >= 1_000:
        return f"{count / 1_000:.{decimals}f}k"
    return str(count)


class SessionManager:
    """单会话管理器。

    管理内存中的当前会话状态，并在适当时机触发持久化。
    """

    def __init__(self, settings: Settings) -> None:
        """初始化会话管理器。

        Args:
            settings: 应用配置。
        """
        self._settings = settings
        self._record: SessionRecord = SessionRecord(
            messages=[],
            created_at=datetime.now(UTC),
        )
        self._has_been_persisted: bool = False

    @property
    def messages(self) -> list[ModelMessage]:
        """当前会话消息列表(只读引用)。"""
        return self._record.messages

    def reset(self) -> None:
        """清空当前会话上下文(/new)。"""
        self._record = SessionRecord(
            messages=[],
            created_at=datetime.now(UTC),
        )
        self._has_been_persisted = False

    def append_messages(self, messages: list[ModelMessage]) -> None:
        """将新消息追加到当前会话并持久化。

        在 AI 一次完整调用结束后调用，确保会话记录包含最新上下文。

        Args:
            messages: 追加到会话的消息列表。
        """
        self._record.messages.extend(messages)
        self._persist()

    def append_error(self, error_text: str) -> None:
        """将 AI 调用错误作为文本记录到会话历史中。

        Args:
            error_text: 错误描述文本。
        """
        from pydantic_ai.messages import TextPart

        error_msg = ModelResponse(
            parts=[TextPart(content=error_text)],
            model_name="error",
        )
        self._record.messages.append(error_msg)
        self._persist()

    def usage_text(self) -> str:
        """返回当前会话 token 用量文本(/usage)。

        格式类似: 50%,500.0k/1m
        """
        total_input = 0
        total_output = 0
        for msg in self._record.messages:
            if isinstance(msg, ModelResponse) and msg.usage:
                total_input += msg.usage.input_tokens or 0
                total_output += msg.usage.output_tokens or 0
        total = total_input + total_output
        max_tokens = self._settings.model_max_context_tokens
        pct = (total / max_tokens * 100) if max_tokens else 0
        return (
            f"{pct:.0f}%,{_format_token_count(total, decimals=1)}/{_format_token_count(max_tokens)}"
        )

    def _persist(self) -> None:
        """将当前会话状态写入磁盘。"""
        save_session(self._record, self._settings)
        self._has_been_persisted = True
