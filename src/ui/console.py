"""UI 层:本地管理员控制台交互循环。

提供命令模式与聊天模式两种交互状态。
"""

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from src.config.settings import Settings
from src.runtime.core import handle_console_input
from src.service.ai_chat import ChatService
from src.service.session_manager import SessionManager

console = Console()


def _clear_screen() -> None:
    """清除终端屏幕输出。"""
    console.clear()


def _print_welcome() -> None:
    """打印控制台欢迎信息。"""
    console.print(
        Panel.fit(
            "[bold cyan]TypeClaw 控制台[/bold cyan]\n"
            "输入 /help 查看可用命令，/chat 进入 AI 对话模式",
            title="欢迎",
            border_style="green",
        )
    )


def _print_prompt(is_chat: bool) -> None:
    """打印输入提示符。"""
    symbol = "💬" if is_chat else "⚡"
    console.print(f"{symbol} ", end="")


async def run_console(settings: Settings) -> None:
    """启动本地控制台交互循环。

    Args:
        settings: 应用配置。
    """
    session_mgr = SessionManager(settings)
    chat_service = ChatService(settings)
    is_chat_mode = False

    _clear_screen()
    _print_welcome()

    while True:
        try:
            _print_prompt(is_chat_mode)
            user_input = input()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]再见。[/dim]")
            break

        response = await handle_console_input(
            user_input, session_mgr, chat_service, settings, is_chat_mode
        )

        if response == "__CLEAR_SCREEN__":
            _clear_screen()
            continue

        if response == "__ENTER_CHAT_MODE__":
            is_chat_mode = True
            _clear_screen()
            console.print(
                Panel.fit(
                    "[bold magenta]已进入 AI 对话模式[/bold magenta]\n"
                    "输入 quit 或 exit 退出，回到常规控制台。",
                    border_style="magenta",
                )
            )
            continue

        if response == "__EXIT_CHAT_MODE__":
            is_chat_mode = False
            console.print(
                Panel.fit(
                    "[dim]已退出 AI 对话模式，回到常规控制台。[/dim]",
                    border_style="green",
                )
            )
            continue

        if response:
            # 尝试以 Markdown 渲染，失败则纯文本输出
            try:
                console.print(Markdown(response))
            except Exception:
                console.print(response)
