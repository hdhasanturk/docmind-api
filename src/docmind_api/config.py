"""Uygulama Ayarlari Modulu."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Uygulama ayarlarini tutan sinif."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "DocMind API"
    debug: bool = False
    default_chunk_size: int = 500
    default_overlap: int = 50


settings = Settings()
