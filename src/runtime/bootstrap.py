"""Runtime 层:应用启动引导。

负责日志系统初始化等启动阶段配置，
属于 Runtime 层的“应用启动”职责。
"""

import logging
import sys
from pathlib import Path

from src.config.settings import Settings


def setup_logging(settings: Settings) -> None:
    """初始化分层日志系统。

    按 repo / service / runtime 三个层级输出到独立日志文件，
    同时在控制台输出 info 级别以上的日志。

    Args:
        settings: 应用配置，提供日志等级与数据目录路径。
    """
    log_dir = Path(settings.app_data_dir) / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    log_level = getattr(logging, settings.log_level.upper(), logging.DEBUG)
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    _setup_layer_logger("repo", log_dir / "repo.log", log_level, formatter)
    _setup_layer_logger("service", log_dir / "service.log", log_level, formatter)
    _setup_layer_logger("runtime", log_dir / "runtime.log", log_level, formatter)

    # 控制台输出(仅 INFO 及以上)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    root_logger.addHandler(console_handler)

    logging.getLogger("runtime").info("日志系统初始化完成")


def _setup_layer_logger(
    name: str,
    path: Path,
    level: int,
    formatter: logging.Formatter,
) -> None:
    """为单个层级配置 FileHandler。

    Args:
        name: logger 名称(repo / service / runtime)。
        path: 日志文件路径。
        level: 日志等级。
        formatter: 日志格式器。
    """
    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setFormatter(formatter)
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.addHandler(handler)
