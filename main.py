"""TypeClaw 项目入口。

项目根目录的启动脚本，委托给 src/main.py 中的 main() 协程。
用法: uv run python main.py
"""

import asyncio

from src.main import main

if __name__ == "__main__":
    asyncio.run(main())
