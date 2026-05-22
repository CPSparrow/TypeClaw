"""Repo 层:会话记录持久化。

提供 SessionRecord 的加载与保存能力，文件格式为 JSON，
存储在 ./app_data/sessions/ 下，文件名使用 created_at 的时间戳格式。
"""

import json
from datetime import datetime
from pathlib import Path

from src.config.settings import Settings
from src.types.session import SessionRecord


def _session_dir(settings: Settings) -> Path:
    """获取会话文件存储目录。"""
    path = Path(settings.app_data_dir) / "sessions"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _filename(ts: datetime) -> str:
    """根据时间戳生成会话文件名（毫秒精度防覆盖）。"""
    return ts.strftime("%Y%m%d-%H%M%S-%f") + ".json"


def save_session(record: SessionRecord, settings: Settings) -> None:
    """将会话记录写入磁盘。

    若该 created_at 对应的文件已存在，则覆盖写入最新状态；
    否则新建文件。

    Args:
        record: 要保存的会话记录。
        settings: 应用配置，用于确定 app_data 目录。
    """
    sdir = _session_dir(settings)
    file_path = sdir / _filename(record.created_at)
    file_path.write_text(
        json.dumps(record.model_dump(mode="json"), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_session(ts: datetime, settings: Settings) -> SessionRecord | None:
    """按时间戳加载已存在的会话记录。

    Args:
        ts: 会话创建时间。
        settings: 应用配置。

    Returns:
        存在的 SessionRecord，若文件不存在则返回 None。
    """
    sdir = _session_dir(settings)
    file_path = sdir / _filename(ts)
    if not file_path.exists():
        return None
    raw = json.loads(file_path.read_text(encoding="utf-8"))
    return SessionRecord.model_validate(raw)
