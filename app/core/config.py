from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Finance AI API"
    APP_ENV: str = "development"
    API_V1_PREFIX: str = "/api"
    ALLOWED_ORIGINS: str = "*"

    DATABASE_URL: str = "sqlite:///./finance_ai.db"

    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama3-8b-8192"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    def get_allowed_origins_list(self) -> list[str]:
        if self.ALLOWED_ORIGINS.strip() == "*":
            return ["*"]
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]


settings = Settings()