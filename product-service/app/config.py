import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "mysql+mysqlconnector://root:ecommerce@mysql:3306/ecommerce_products"
    )
    
    class Config:
        env_file = ".env"

settings = Settings()
