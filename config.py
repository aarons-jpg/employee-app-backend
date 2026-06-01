"""
Application settings loaded from environment variables.
Values are read from a .env file in development; set directly in staging/production.
"""

# import os

# from dotenv import load_dotenv

# load_dotenv()

# DATABASE_URL: str = os.environ["DATABASE_URL"]
# APP_ENV: str = os.getenv("APP_ENV", "development")

from pydantic_settings import BaseSettings, SettingsConfigDict

class settings(BaseSettings):
    database_url: str
    app_env: str
    debug: bool = False

    model_config= SettingsConfigDict(
        env_file=".env"
    )
    jwt_algorithm:str
    jwt_secret:str
    jwt_expiry_minutes:int
    refresh_expiry_days:int








settings= settings()
