# PydanticAI 与 DeepSeek 参考

本文记录 TypeClaw 第一轮接入 AI 对话内核时需要关注的官方信息与项目决策。

## 1. PydanticAI OpenAI 兼容接入

PydanticAI 官方文档说明，OpenAI 兼容模型可以通过 `OpenAIChatModel` 配合 `OpenAIProvider` 接入，并显式传入 `base_url` 与 `api_key`。

参考入口:

- https://ai.pydantic.dev/models/openai/

项目决策:

- 第一轮使用 `PydanticAI` 作为 AI 对话内核。
- 底层供应商按 OpenAI Chat Completions 兼容接口接入。
- 模型名、`base_url`、`api_key` 由项目配置提供。
- 第一轮不使用流式输出，统一采用非流式调用。

## 2. DeepSeek v4 相关信息

DeepSeek 官方文档显示，DeepSeek API 支持 OpenAI Chat Completions 接口；DeepSeek v4 相关模型包括 `deepseek-v4-pro` 与 `deepseek-v4-flash`，并支持 1M 上下文。我们使用 `deepseek-v4-flash`

参考入口:

- https://api-docs.deepseek.com/
- https://api-docs.deepseek.com/news/news260424

项目决策:

- 第一轮默认按当前配置模型的最大上下文为 `1m` token 计算。
- 第一轮不做多模型上下文上限动态适配。
- `deepseek-chat` 与 `deepseek-reasoner` 属于兼容名称，不作为第一轮首选模型名。

## 3. usage 与 token 统计

PydanticAI 的运行结果提供 `usage()` 方法用于返回整个 run 的用量信息；消息结构中也会包含类似 `RequestUsage(input_tokens=..., output_tokens=...)` 的 token 用量。

参考入口:

- https://ai.pydantic.dev/api/result/
- https://ai.pydantic.dev/agents/

项目决策:

- `/usage` 的单位是 token。
- `/usage` 展示当前会话上下文总 token 使用情况，占当前模型最大上下文的比例。
- 当前会话上下文 token 包括输入上下文与模型输出内容，即应同时纳入历史 input 与 output。
- 第一轮优先使用 PydanticAI / 模型返回的 usage 信息，不以字符数估算冒充精确 token 统计。
- 如果模型或 SDK 未返回可用 usage，系统应明确提示 usage 暂不可用。

## 4. 非流式输出

第一轮产品形态最终只向飞书返回完整文本结果，不需要边生成边展示。

项目决策:

- 第一轮不使用流式输出。
- 会话记录在一次非流式调用完成或异常后更新。
- 后续若要优化飞书体验，再单独设计流式或分段输出策略。
