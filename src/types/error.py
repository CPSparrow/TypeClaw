"""Types 层:异常记录类型定义。

ErrorInfo 是写入 exceptions.jsonl 的统一结构。
"""

from datetime import datetime

from pydantic import BaseModel, Field


class ErrorInfo(BaseModel):
    """统一异常记录。"""

    timestamp: datetime = Field(description="异常发生时间")
    traceback: str = Field(description="完整异常堆栈")
