from pydantic import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str = "change-me-to-secure-random-value"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    DATABASE_URL: str = "postgresql://postgres:postgres@db:5432/funding"

    class Config:
        env_file = ".env"


settings = Settings()
