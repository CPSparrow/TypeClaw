"""Service 层:AI 对话内核封装。

通过 PydanticAI 与底层模型交互，提供非流式对话能力。
Agent 及底层连接在模块级别惰性创建并复用，避免每次对话重复初始化。
"""

from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider
from src.config.settings import Settings

_agent: Agent | None = None
"""模块级 Agent 缓存，整个进程生命周期内复用同一个实例。"""


def _get_agent(settings: Settings) -> Agent:
    """惰性获取或创建 PydanticAI Agent。

    首次调用时根据 Settings 构造 Agent 并缓存，
    后续调用直接返回缓存实例。
    """
    global _agent
    if _agent is None:
        model = OpenAIModel(
            settings.model_name,
            provider=OpenAIProvider(
                base_url=settings.model_base_url,
                api_key=settings.model_api_key,
            ),
        )
        _agent = Agent(model)
    return _agent


async def chat_with_ai(
    user_text: str,
    history: list[ModelMessage],
    settings: Settings,
) -> tuple[str, list[ModelMessage]]:
    """发送用户消息给 AI 并获取非流式回复。

    Args:
        user_text: 用户输入的纯文本。
        history: 当前会话历史消息列表(PydanticAI ModelMessage)。
        settings: 应用配置，包含模型参数。

    Returns:
        (reply_text, updated_history)
        - reply_text: AI 的回复文本。
        - updated_history: 更新后的完整消息列表(包含本次交互)。

    Raises:
        底层 API 异常将直接向上传播，由 Runtime 边界捕获。
    """
    agent = _get_agent(settings)
    result = await agent.run(user_text, message_history=history)
    return result.output, result.all_messages()
