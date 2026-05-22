"""Service 层:命令匹配与执行。

提供统一的命令前缀匹配、帮助生成和命令执行逻辑。
所有入口(飞书、控制台)共享同一套规则，但使用不同的 CommandSet 实例。
"""

import logging

from src.config.settings import Settings
from src.repo.log_reader import read_log
from src.types.command import CommandSet

service_logger = logging.getLogger("service")


def _format_help(cmd_set: CommandSet) -> str:
    """为给定 CommandSet 生成 /help 文本。"""
    lines: list[str] = [cmd_set.desc, ""]
    for cmd in cmd_set.command_list:
        lines.append(f"  /{cmd.name} — {cmd.desc}")
    return "\n".join(lines)


def _format_cmd_help(name: str, cmd_set: CommandSet) -> str | None:
    """为单个命令生成 --help 文本。"""
    for cmd in cmd_set.command_list:
        if cmd.name == name:
            lines: list[str] = [f"/{cmd.name} — {cmd.desc}"]
            if cmd.args:
                lines.append("")
                lines.append("可用参数:")
                for arg, desc in cmd.args.items():
                    lines.append(f"  {arg} — {desc}")
            return "\n".join(lines)
    return None


def _find_unique_prefix(prefix: str, cmd_set: CommandSet) -> str | None:
    """基于前缀查找唯一匹配的命令名。

    若只有一个命令以 prefix 开头，返回其完整命令名；
    否则返回 None。
    """
    matches = [cmd.name for cmd in cmd_set.command_list if cmd.name.startswith(prefix)]
    return matches[0] if len(matches) == 1 else None


def match_command(
    raw: str,
    cmd_set: CommandSet,
) -> tuple[str | None, str | None]:
    """尝试将用户输入匹配为命令。

    返回 (命令名或 None, 响应文本或 None)。
    若返回的响应文本非空，表示已处理(如 /help、前缀提示、错误提示)，
    调用方应直接输出而不再进入对话逻辑。

    Args:
        raw: 用户输入的原始文本(已确认以 '/' 开头，不含前导斜杠)。
        cmd_set: 当前入口对应的命令集合。

    Returns:
        (matched_cmd_name, direct_response)
        - matched_cmd_name: 精确匹配到的命令名，若未匹配则为 None。
        - direct_response: 若已可直接返回给用户，则为响应文本；否则为 None。
    """
    # /help 是内置行为，不注册在 command_list 中
    if raw == "help" or raw == "h":
        service_logger.debug("匹配到 /help 请求")
        return None, _format_help(cmd_set)

    # 检查 --help 后缀
    if " --help" in raw:
        name = raw.split(" ")[0]
        help_text = _format_cmd_help(name, cmd_set)
        if help_text:
            return None, help_text
        return None, f"未知命令: /{name}\n\n" + _format_help(cmd_set)

    # 精确匹配
    names = {cmd.name for cmd in cmd_set.command_list}
    if raw in names:
        service_logger.debug("精确匹配命令: /%s", raw)
        return raw, None

    # 前缀匹配
    unique = _find_unique_prefix(raw, cmd_set)
    if unique:
        service_logger.debug("前缀提示: 输入 '/%s' 可能为 '/%s'", raw, unique)
        return None, f"您是否想输入: /{unique}？请完整输入。\n\n" + _format_help(cmd_set)

    # 无匹配
    service_logger.debug("未知命令: /%s", raw)
    return None, f"未知命令: /{raw}\n\n" + _format_help(cmd_set)


def execute_command(
    cmd_name: str,
    args_text: str | None,
    cmd_set: CommandSet,
    settings: Settings,
) -> str:
    """执行已匹配到的命令。

    Args:
        cmd_name: 精确匹配到的命令名。
        args_text: 命令后的参数文本(可能为 None 或空字符串)。
        cmd_set: 当前入口对应的命令集合。
        settings: 应用配置。

    Returns:
        命令执行结果文本，直接展示给用户。
    """
    # 注:/help 已在 match_command 中处理，不会进入此处
    match cmd_name:
        case "status":
            return "系统当前运行正常。"
        case "clear":
            # UI 层负责实际清屏，这里只返回标记字符串
            return "__CLEAR_SCREEN__"
        case "log":
            layer = (args_text or "").strip()
            if not layer:
                return "请指定日志层级，例如: /log runtime"
            lines = read_log(layer, settings)
            if not lines:
                return f"无法读取层级 '{layer}' 的日志。"
            return "\n".join(lines)
        case "chat":
            return "__ENTER_CHAT_MODE__"
        case _:
            service_logger.warning("未实现的命令: /%s", cmd_name)
            return f"命令 /{cmd_name} 尚未实现。"
