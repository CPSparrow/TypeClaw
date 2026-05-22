"""Service 层:AI 对话内核封装。

通过 PydanticAI 与底层模型交互，提供非流式对话能力。
ChatService 类通过 __init__ 注入 Settings，每个实例持有独立 Agent。
"""

from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider
from src.config.settings import Settings


class ChatService:
    """AI 对话服务，管理 Agent 生命周期。

    每个实例持有一个独立的 PydanticAI Agent，
    通过 __init__ 注入 Settings 而非模块级全局变量。
    """

    def __init__(self, settings: Settings) -> None:
        """初始化 ChatService。

        Args:
            settings: 应用配置，包含模型参数。
        """
        model = OpenAIModel(
            settings.model_name,
            provider=OpenAIProvider(
                base_url=settings.model_base_url,
                api_key=settings.model_api_key,
            ),
        )
        self._agent = Agent(model)

    async def chat(
        self,
        user_text: str,
        history: list[ModelMessage],
    ) -> tuple[str, list[ModelMessage]]:
        """发送用户消息给 AI 并获取非流式回复。

        Args:
            user_text: 用户输入的纯文本。
            history: 当前会话历史消息列表(PydanticAI ModelMessage)。

        Returns:
            (reply_text, updated_history)
            - reply_text: AI 的回复文本。
            - updated_history: 更新后的完整消息列表(包含本次交互)。

        Raises:
            底层 API 异常将直接向上传播，由 Runtime 边界捕获。
        """
        result = await self._agent.run(user_text, message_history=history)
        return result.output, result.all_messages()
