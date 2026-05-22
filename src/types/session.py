"""Types 层:会话记录类型定义。

SessionRecord 是会话 JSON 持久化的数据结构，
消息内容直接使用 PydanticAI 的 ModelMessage。
"""

from datetime import datetime

from pydantic import BaseModel, Field
from pydantic_ai.messages import ModelMessage


class SessionRecord(BaseModel):
    """单次会话的持久化记录。"""

    messages: list[ModelMessage] = Field(
        default_factory=list,
        description="PydanticAI 消息列表，含 role/content/usage",
    )
    created_at: datetime = Field(description="会话文件创建时间")
