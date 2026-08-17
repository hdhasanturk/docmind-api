"""Uygulama ayarları."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Ortam değişkenlerinden okunan ayarlar."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "DocMind API"
    debug: bool = False
    default_chunk_size: int = 500
    default_overlap: int = 50
    database_url: str = "sqlite:///./docmind.db"


settings = Settings()
