from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


# Locate backend/.env relative to this file.
ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    # Application settings
    app_name: str = "DocuMind"
    app_env: str = "development"
    debug: bool = True
    api_v1_prefix: str = "/api/v1"

    # MongoDB settings
    mongodb_url: str = "mongodb://localhost:27017"
    mongodb_database: str = "documind"

    # AI settings
    openai_api_key: SecretStr | None = None

    # Security settings
    secret_key: SecretStr | None = None

    # Backblaze B2 settings
    b2_key_id: str
    b2_application_key: SecretStr
    b2_bucket_name: str
    b2_endpoint_url: str
    b2_region: str

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


# Create one shared settings instance.
settings = Settings()