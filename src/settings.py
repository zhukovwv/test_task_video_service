from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_NAME: str = Field(default="Video Service")
    APP_HOST: str = Field(default="0.0.0.0")
    APP_PORT: int = Field(default=8000)

    PG_HOST: str = Field(...)
    PG_PORT: int = Field(default=5432)
    PG_DB: str = Field(...)
    PG_USER: str = Field(...)
    PG_PASSWORD: str = Field(...)

    @property
    def pg_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.PG_USER}:"
            f"{self.PG_PASSWORD}@"
            f"{self.PG_HOST}:"
            f"{self.PG_PORT}/{self.PG_DB}"
        )


settings = Settings()
