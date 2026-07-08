from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings shared by apps and workers."""

    service_name: str = "DataOps Sentinel"
    service_version: str = "0.1.0"
    environment: str = "local"

    model_config = SettingsConfigDict(env_prefix="DATAOPS_", extra="ignore")
