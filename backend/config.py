from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    deepseek_api_key: str = Field(default="", alias="DEEPSEEK_API_KEY")
    anthropic_api_key: str = Field(default="", alias="ANTHROPIC_API_KEY")
    quality_threshold: float = Field(default=7.0, alias="QUALITY_THRESHOLD")
    healing_trigger_count: int = Field(default=3, alias="HEALING_TRIGGER_COUNT")
    app_env: str = Field(default="development", alias="APP_ENV")

    database_url: str = "sqlite+aiosqlite:///./self_healing.db"

    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_model: str = "deepseek-chat"
    judge_model: str = "claude-opus-4-5"

    model_config = {"env_file": ".env", "populate_by_name": True}


@lru_cache
def get_settings() -> Settings:
    return Settings()
