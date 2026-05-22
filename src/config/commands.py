"""Config 层:命令集合实例定义。

飞书侧和控制台侧各持有一个 CommandSet，类型相同、内容不同。
"""

from src.types.command import CommandDef, CommandSet

feishu_command_set = CommandSet(
    desc="飞书用户可用命令:",
    command_list=[
        CommandDef(
            name="usage",
            desc="显示当前对话上下文 token 用量",
        ),
        CommandDef(
            name="new",
            desc="清空当前对话上下文并开始新会话",
        ),
    ],
)

console_command_set = CommandSet(
    desc="控制台管理员命令:",
    command_list=[
        CommandDef(
            name="status",
            desc="显示系统当前运行状态",
        ),
        CommandDef(
            name="chat",
            desc="进入 AI 对话模式，输入 quit 或 exit 退出",
        ),
        CommandDef(
            name="log",
            desc="查看指定层级的最近 10 行日志",
            args={
                "repo": "Repo 层日志(数据持久化相关)",
                "service": "Service 层日志(业务决策相关)",
                "runtime": "Runtime 层日志(请求/外部集成相关)",
            },
        ),
        CommandDef(
            name="clear",
            desc="清除当前终端屏幕输出",
        ),
    ],
)
