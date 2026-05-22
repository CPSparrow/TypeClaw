"""Repo 层:日志文件读取。

提供按层级读取最近 N 行日志的能力。
"""

from pathlib import Path

from src.config.settings import Settings

LOG_LAYER_MAP: dict[str, str] = {
    "repo": "repo.log",
    "service": "service.log",
    "runtime": "runtime.log",
}


def read_log(layer: str, settings: Settings, lines: int = 10) -> list[str]:
    """读取指定层级日志文件的最后 N 行。

    Args:
        layer: 日志层级，如 repo / service / runtime。
        settings: 应用配置。
        lines: 要读取的行数，默认 10。

    Returns:
        日志行列表；若文件不存在或层级无效则返回空列表。
    """
    if layer not in LOG_LAYER_MAP:
        return []
    log_path = Path(settings.app_data_dir) / "logs" / LOG_LAYER_MAP[layer]
    if not log_path.exists():
        return []
    with log_path.open("r", encoding="utf-8") as f:
        all_lines = f.readlines()
    # 去除末尾换行符
    return [line.removesuffix("\n") for line in all_lines[-lines:]]
