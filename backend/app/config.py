from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = BASE_DIR.parent
ENV_FILE = PROJECT_ROOT.parent / ".env"


class Settings(BaseSettings):
    app_name: str = "AI Quant Backend"
    environment: str = "development"
    api_v1_prefix: str = "/api"
    sqlite_path: str = "ai_quant.db"

    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def sqlite_file(self) -> Path:
        return PROJECT_ROOT / self.sqlite_path

    @property
    def database_url(self) -> str:
        return f"sqlite:///{self.sqlite_file.as_posix()}"


settings = Settings()
