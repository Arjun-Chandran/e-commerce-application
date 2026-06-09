import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    USER_SERVICE_URL: str = os.getenv(
        "USER_SERVICE_URL",
        "http://user-service:8001"
    )
    PRODUCT_SERVICE_URL: str = os.getenv(
        "PRODUCT_SERVICE_URL",
        "http://product-service:8002"
    )
    ORDER_SERVICE_URL: str = os.getenv(
        "ORDER_SERVICE_URL",
        "http://order-service:8003"
    )
    PAYMENT_SERVICE_URL: str = os.getenv(
        "PAYMENT_SERVICE_URL",
        "http://payment-service:8004"
    )
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    
    class Config:
        env_file = ".env"

settings = Settings()
