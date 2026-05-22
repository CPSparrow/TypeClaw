"""Types 层:命令系统核心类型定义。

定义 CommandDef(单个命令定义)和 CommandSet(命令集合)，
不包含匹配/执行逻辑。
"""

from pydantic import BaseModel, Field


class CommandDef(BaseModel):
    """单个命令的静态定义。

    /help 不注册为 CommandDef，由 CommandSet 提供内置帮助行为。
    """

    name: str = Field(description="命令名，不含斜杠前缀")
    desc: str = Field(description="命令说明，/xxx --help 时返回")
    args: dict[str, str] = Field(
        default_factory=dict,
        description="参数名到说明的映射，无参命令为空字典",
    )


class CommandSet(BaseModel):
    """一组命令的集合，对应一个入口(飞书或控制台)。"""

    desc: str = Field(description="入口描述，/help 时首先展示")
    command_list: list[CommandDef] = Field(description="注册的命令列表")
