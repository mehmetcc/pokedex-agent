from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="POKEMON_AGENT__",
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        validate_default=True,
        frozen=True,
    )

    port: int = Field(
        default=8000, ge=1024, le=65535, description="The port the server listens on"
    )

    @staticmethod
    @lru_cache(maxsize=1)
    def load() -> "Settings":
        return Settings()
