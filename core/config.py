from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from typing import List, Optional
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    DATABASE_URL: str = Field(default="postgresql://postgres:postgres@localhost:5432/commute_io")
    SECRET_KEY: str = Field(default="change-me-in-production")
    ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30)

    REDIS_URL: str = Field(default="redis://localhost:6379")

    MAILJET_API_KEY: Optional[str] = Field(default=None)
    MAILJET_SECRET_KEY: Optional[str] = Field(default=None)
    MAILJET_SENDER_EMAIL: str = Field(default="no-reply@example.com")

    SMTP_SERVER: str = Field(default="smtp.gmail.com")
    SMTP_PORT: int = Field(default=587)
    SMTP_USERNAME: Optional[str] = Field(default=None)
    SMTP_PASSWORD: Optional[str] = Field(default=None)

    ALLOWED_HOSTS: List[str] = Field(default_factory=lambda: ["*"])
    FRONTEND_URL: str = Field(default="http://localhost:8081")
    GROQ_API_KEY: Optional[str] = Field(default=None)
    ENVIRONMENT: str = Field(default="development")

    ULTRAMSG_INSTANCE_ID: str = Field(default="")
    ULTRAMSG_TOKEN: str = Field(default="")


settings = Settings()