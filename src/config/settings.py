from dotenv import load_dotenv
from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    SHORT_CODE_LENGTH: int = 6
    SHORT_URL_PREFIX: str = "/s/{code}"
    API_PREFIX: str = "/api/v1"

    SERVICE_HOST: str
    SQLITE_FILE_PATH : str
    ENVIRONMENT: str

    @computed_field
    @property
    def debug(self) -> bool:
        return self.ENVIRONMENT == "test"

    @computed_field
    @property
    def database_dsn(self) -> str:
        return f"sqlite+aiosqlite:///{self.SQLITE_FILE_PATH}"


settings = Settings()
