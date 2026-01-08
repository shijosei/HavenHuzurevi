from pydantic import BaseModel

class Settings(BaseModel):
    app_name: str = "HavenHuzurevi"
    jwt_secret_key: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 8
    sqlite_path: str = "sqlite:///huzurevi.db"

settings = Settings()