from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    MYSQL_HOST: str = "mysql"
    MYSQL_PORT: int = 3306
    MYSQL_USER: str = "root"
    MYSQL_PASSWORD: str = "root"
    MYSQL_DB: str = "qa_platform"
    REDIS_URL: str = "redis://redis:6379/0"
    JWT_SECRET: str = "change-me-in-production"
    JWT_EXPIRE_SECONDS: int = 3600
    RATE_LIMIT_PER_MINUTE: int = 180
    HTTP_TIMEOUT_SECONDS: int = 25
    LOG_DIR: str = "logs"
    THREAD_POOL_MAX_WORKERS: int = 20
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
settings = Settings()
