"""Repo 层:数据持久化与文件读写。

依赖 Types、Config 层，为上层提供具名、有领域语义的持久化接口。
禁止在本层以外直接操作文件系统或底层数据库驱动。
"""

from .exceptions import append_exception
from .sessions import load_session, save_session

__all__ = ["append_exception", "load_session", "save_session"]
