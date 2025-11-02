from pydantic_settings import BaseSettings
from pydantic import Field
from functools import lru_cache

class Settings(BaseSettings):
    app_name: str = Field(default="banking-app")
    app_env: str = Field(default="local")
    app_debug: bool = Field(default=True)

    # Database
    postgres_host: str | None = None
    postgres_port: int | None = None
    postgres_db: str | None = None
    postgres_user: str | None = None
    postgres_password: str | None = None

    sqlite_url: str | None = None  # e.g., sqlite:///./local.db

    # Security
    jwt_secret: str = Field(default="please-change-me")
    jwt_alg: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30)

    # Observability
    log_level: str = Field(default="INFO")

    class Config:
        env_file = ".env"
        extra = "ignore"

    @property
    def database_url(self) -> str:
        if self.sqlite_url:
            return self.sqlite_url
        if all([self.postgres_host, self.postgres_db, self.postgres_user, self.postgres_password]):
            return (f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
                    f"@{self.postgres_host}:{self.postgres_port or 5432}/{self.postgres_db}")
        # Fallback to SQLite file if nothing set
        return "sqlite:///./local.db"

@lru_cache
def get_settings() -> Settings:
    return Settings()
