from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="POKEDEX_AGENT__",
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        validate_default=True,
        frozen=True,
    )

    model_path: str = Field(
        default="models/DeepSeek-R1-MLX-8bit",
        description="Path to the MLX model directory",
    )

    port: int = Field(
        default=8000, ge=1024, le=65535, description="The port the server listens on"
    )

    @staticmethod
    @lru_cache(maxsize=1)
    def load() -> "Settings":
        return Settings()
