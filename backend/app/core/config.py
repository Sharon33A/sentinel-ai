from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Sentinel AI API"
    environment: str = "development"

    frontend_url: str = "http://localhost:3000"
    database_url: str = "sqlite+aiosqlite:///./sentinel.db"

    gemini_api_key: str | None = None

    datahub_gms_url: str = "http://localhost:8080"
    datahub_token: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def allowed_origins(self) -> list[str]:
        return [self.frontend_url]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()