import httpx
from app.config import settings
from jose import JWTError, jwt
import logging

logger = logging.getLogger(__name__)

async def register_user(full_name: str, email: str, password: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.USER_SERVICE_URL}/api/users/register",
                json={
                    "full_name": full_name,
                    "email": email,
                    "password": password,
                    "password_confirm": password
                }
            )
            return response.json()
    except Exception as e:
        logger.error(f"Registration failed: {e}")
        raise

async def login_user(email: str, password: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.USER_SERVICE_URL}/api/users/login",
                json={"email": email, "password": password}
            )
            return response.json()
    except Exception as e:
        logger.error(f"Login failed: {e}")
        raise

async def get_user_profile(user_id: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{settings.USER_SERVICE_URL}/api/users/profile/{user_id}"
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to get user profile: {e}")
        raise

async def get_products():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{settings.PRODUCT_SERVICE_URL}/api/products/"
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to get products: {e}")
        raise

async def get_product(product_id: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{settings.PRODUCT_SERVICE_URL}/api/products/{product_id}"
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to get product: {e}")
        raise

async def create_order(user_id: int, product_id: int, quantity: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.ORDER_SERVICE_URL}/api/orders/",
                json={
                    "user_id": user_id,
                    "product_id": product_id,
                    "quantity": quantity
                }
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to create order: {e}")
        raise

async def get_user_orders(user_id: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{settings.ORDER_SERVICE_URL}/api/orders/user/{user_id}"
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to get user orders: {e}")
        raise

def verify_token(token: str):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        return payload
    except JWTError:
        return None
