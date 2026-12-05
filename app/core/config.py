from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

from app.exceptions import ConfigError


class Settings(BaseSettings):
    """全局配置中心：所有环境变量统一从这里读取，取代散落的 load_dotenv。"""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    deepseek_api_key: str = ""
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_model: str = "deepseek-chat"
    deepseek_temperature: float = 0.1

    @property
    def chat_completions_url(self) -> str:
        return f"{self.deepseek_base_url.rstrip('/')}/chat/completions"


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    if not settings.deepseek_api_key:
        raise ConfigError("没有找到 DEEPSEEK_API_KEY，请参考 .env.example 在 .env 中配置")
    return settings
