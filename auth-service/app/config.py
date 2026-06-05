from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    okta_domain: str
    okta_issuer: str
    okta_audience: str
    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
