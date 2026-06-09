import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "mysql+mysqlconnector://root:ecommerce@mysql:3306/ecommerce_orders"
    )
    PRODUCT_SERVICE_URL: str = os.getenv(
        "PRODUCT_SERVICE_URL",
        "http://product-service:8002"
    )
    PAYMENT_SERVICE_URL: str = os.getenv(
        "PAYMENT_SERVICE_URL",
        "http://payment-service:8003"
    )
    
    class Config:
        env_file = ".env"

settings = Settings()
