from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_host: str = "localhost"
    db_user: str = "estudiante"
    db_password: str = "1234"
    db_name: str = "dramelly_pets"
    sqlite_test_db: str = "dramelly_pets.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
