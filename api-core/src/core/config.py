from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from pydantic import Field

API_CORE_ENV = Path(__file__).resolve().parents[2] #This should be absolute path going to /api-core. Docker path problems are painful.

class Settings(BaseSettings):
    mongodb_uri: str = Field(default=...) #Needed to silence false positive from PyLance
    mongo_db_name: str = Field(default=...)

    model_config = SettingsConfigDict(
        env_file = API_CORE_ENV / ".env"
    )

settings = Settings()