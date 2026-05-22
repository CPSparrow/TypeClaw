"""Config 层:应用配置入口。

使用 pydantic-settings 统一管理所有启动前配置，
支持从环境变量和 .env 文件加载。
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """TypeClaw 应用配置。

    所有配置项通过环境变量或 .env 文件提供，
    禁止在业务代码中直接调用 os.getenv。
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="forbid",
    )

    # 飞书配置
    feishu_app_id: str = ""
    feishu_app_secret: str = ""

    # AI 模型配置（DeepSeek 固定值，仅 API Key 需填写）
    model_base_url: str = "https://api.deepseek.com/"
    model_api_key: str = ""
    model_name: str = "deepseek-v4-flash"
    model_max_context_tokens: int = 1_000_000

    # 应用路径配置
    app_data_dir: str = "./app_data"

    # 日志配置
    log_level: str = "DEBUG"
