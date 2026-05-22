"""TypeClaw 应用主入口——Runtime 层组装边界。

负责加载配置、初始化日志、启动控制台交互循环，
并在顶层捕获未处理异常。
"""

import asyncio
import logging
import traceback
from datetime import UTC, datetime

from src.config.settings import Settings
from src.repo.exceptions import append_exception
from src.runtime.bootstrap import setup_logging
from src.types.error import ErrorInfo
from src.ui.console import run_console


async def main() -> None:
    """应用主协程:加载配置 → 初始化日志 → 启动控制台。"""
    settings = Settings()
    setup_logging(settings)

    runtime_logger = logging.getLogger("runtime")
    runtime_logger.info("TypeClaw 启动")

    try:
        await run_console(settings)
    except Exception:
        tb = traceback.format_exc()
        runtime_logger.error("顶层异常: %s", tb)
        append_exception(
            ErrorInfo(timestamp=datetime.now(UTC), traceback=tb),
            settings,
        )
        raise
    finally:
        runtime_logger.info("TypeClaw 关闭")


if __name__ == "__main__":
    asyncio.run(main())
