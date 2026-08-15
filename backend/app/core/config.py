from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "WhatsApp Clone"
    app_env: str = "development"
    debug: bool = False

    database_url: str = "mysql+pymysql://user:password@localhost:3306/whatsapp_clone"
    mysql_host: str = "localhost"
    mysql_port: int = 3306
    mysql_user: str = "user"
    mysql_password: str = "password"
    mysql_database: str = "whatsapp_clone"

    secret_key: str = "replace-with-a-secure-random-secret"
    cors_origins: str = "http://localhost:5173"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()
