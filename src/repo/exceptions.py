"""Repo 层:异常轨迹持久化。

将 ErrorInfo 追加写入 ./app_data/exceptions.jsonl，每行一个 JSON 对象。
"""

import json
from pathlib import Path

from src.config.settings import Settings
from src.types.error import ErrorInfo


def append_exception(error: ErrorInfo, settings: Settings) -> None:
    """将单条异常记录追加到 exceptions.jsonl。

    Args:
        error: 要写入的异常信息。
        settings: 应用配置，用于确定 app_data 目录。
    """
    exceptions_path = Path(settings.app_data_dir) / "exceptions.jsonl"
    exceptions_path.parent.mkdir(parents=True, exist_ok=True)
    with exceptions_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(error.model_dump(mode="json"), ensure_ascii=False) + "\n")
