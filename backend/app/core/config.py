from __future__ import annotations

from functools import lru_cache

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_name: str = Field(
        default="FocusBoard API",
        validation_alias=AliasChoices("APP_NAME", "FOCUSBOARD_BACKEND_APP_NAME"),
    )
    debug: bool = Field(default=False, validation_alias=AliasChoices("DEBUG", "FOCUSBOARD_BACKEND_DEBUG"))
    database_url: str = Field(
        default="sqlite:///./focusboard.db",
        validation_alias=AliasChoices("DATABASE_URL", "FOCUSBOARD_BACKEND_DATABASE_URL"),
    )
    secret_key: str = Field(
        default="change-me",
        validation_alias=AliasChoices("SECRET_KEY", "FOCUSBOARD_BACKEND_SECRET_KEY"),
    )
    access_token_expire_minutes: int = Field(
        default=60,
        validation_alias=AliasChoices(
            "ACCESS_TOKEN_EXPIRE_MINUTES",
            "FOCUSBOARD_BACKEND_ACCESS_TOKEN_EXPIRE_MINUTES",
        ),
    )
    cors_origins: str = Field(
        default="http://127.0.0.1:8550,http://localhost:8550",
        validation_alias=AliasChoices("CORS_ORIGINS", "FOCUSBOARD_BACKEND_CORS_ORIGINS"),
    )

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
