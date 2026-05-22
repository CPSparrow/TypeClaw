# Pydantic Settings 参考

本文记录 TypeClaw 配置系统相关决策。

## 1. Pydantic 与 pydantic-settings 的区别

`pydantic` 的 `BaseModel` 适合定义普通业务数据结构，例如消息、会话、命令结果和配置片段。它负责校验传入的数据，但不会主动从环境变量或 `.env` 文件加载配置。

`pydantic-settings` 的 `BaseSettings` 是面向应用配置的入口。它能从环境变量、`.env` 文件、secrets 文件或自定义来源加载值，并把这些值校验为强类型配置对象。

官方参考:

- https://docs.pydantic.dev/latest/concepts/pydantic_settings/

## 2. 本项目为什么仍然使用 pydantic-settings

虽然 TypeClaw 第一轮没有启动参数需求，且原则上一切配置在启动前已经确定，但系统仍然需要从启动前环境中读取这些确定值，例如:

- 飞书 App ID
- 飞书 App Secret
- DeepSeek / OpenAI 兼容 API Key
- 模型 base_url
- 模型名称
- app_data 路径
- 日志等级

如果只使用 `pydantic.BaseModel`，仍然需要额外代码从 `os.environ`、`.env` 或其他文件中取值，再手动传给模型。这样容易导致配置读取逻辑散落。

`pydantic-settings` 的价值不是“支持运行时动态参数”，而是“把启动前配置加载、类型校验、默认值和错误提示集中到 Config 层”。

## 3. 项目配置原则

- Config 层使用 `pydantic-settings` 定义唯一配置入口。
- 普通业务结构继续使用 `pydantic.BaseModel`。
- 应用代码不得在各层散落调用 `os.getenv`。
- `.env` 可以作为开发环境配置来源，但由 `pydantic-settings` 读取。
- 不直接使用 `python-dotenv` 作为业务代码依赖。

## 4. 简要对比

| 维度                       | pydantic BaseModel | pydantic-settings BaseSettings |
| -------------------------- | ------------------ | ------------------------------ |
| 主要用途                   | 普通数据结构校验   | 应用配置加载与校验             |
| 是否主动读取环境变量       | 否                 | 是                             |
| 是否支持 `.env`            | 否                 | 是                             |
| 是否适合 Config 层入口     | 一般               | 适合                           |
| 是否适合会话/消息/命令类型 | 适合               | 不适合                         |

## 5. 当前决策

TypeClaw 第一轮使用:

- `pydantic` 定义跨层数据结构。
- `pydantic-settings` 定义应用配置。
- 不继续依赖 `python-dotenv`。
