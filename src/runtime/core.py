"""Runtime 层:控制台输入处理核心。

负责接收来自 UI 层的文本输入，区分命令与普通对话，
调度 Service 层执行，并统一捕获异常。
"""

import traceback
from datetime import UTC, datetime

from src.config.commands import console_command_set, feishu_command_set
from src.config.settings import Settings
from src.repo.exceptions import append_exception
from src.service.ai_chat import chat_with_ai
from src.service.commands import execute_command, match_command
from src.service.session_manager import SessionManager
from src.types.error import ErrorInfo


async def handle_console_input(
    text: str,
    session_mgr: SessionManager,
    settings: Settings,
    is_chat_mode: bool = False,
) -> str:
    """处理控制台输入的一行文本。

    Args:
        text: 用户输入的原始文本。
        session_mgr: 当前会话管理器。
        settings: 应用配置。
        is_chat_mode: 是否处于 /chat 模式下。

    Returns:
        应展示给用户的响应文本。
        特殊标记:
        - "__CLEAR_SCREEN__":UI 层应清屏。
        - "__ENTER_CHAT_MODE__":UI 层应切换至聊天模式。
        - "__EXIT_CHAT_MODE__":UI 层应退出聊天模式。
    """
    stripped = text.strip()
    if not stripped:
        return ""

    # 处于 chat 模式时，quit/exit 退出
    if is_chat_mode and stripped.lower() in ("quit", "exit"):
        return "__EXIT_CHAT_MODE__"

    # 以 / 开头视为命令
    if stripped.startswith("/"):
        cmd_text = stripped[1:]
        # chat 模式下使用飞书命令集，否则使用控制台命令集
        cmd_set = feishu_command_set if is_chat_mode else console_command_set
        cmd_name, direct_resp = match_command(cmd_text, cmd_set)
        if direct_resp is not None:
            return direct_resp
        # 精确匹配到命令，执行
        # 分离命令名与参数
        parts = cmd_text.split(" ", 1)
        name = parts[0]
        args_text = parts[1] if len(parts) > 1 else None
        if name == "new":
            session_mgr.reset()
            return "会话已清空，新对话将在全新上下文中继续。"
        if name == "usage":
            return session_mgr.usage_text()
        return execute_command(name, args_text, cmd_set, settings)

    # 普通文本 → AI 对话
    try:
        reply, updated = await chat_with_ai(stripped, session_mgr.messages, settings)
        session_mgr.append_messages(updated[len(session_mgr.messages) :])
        return reply
    except Exception:
        tb = traceback.format_exc()
        append_exception(
            ErrorInfo(timestamp=datetime.now(UTC), traceback=tb),
            settings,
        )
        session_mgr.append_error(f"AI 调用异常:\n{tb}")
        return f"请求出错:\n{tb}"
