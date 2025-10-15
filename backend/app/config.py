
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    app_name: str = "Hasaan Tariq – Distance API"
    allow_origins: List[str] = ["http://localhost:5173"]
    database_url: str
    nominatim_ua: str = "DistanceCalculator/1.0 (hasaan.tariq@bain.com)"

    class Config:
        env_file = ".env"

settings = Settings()

