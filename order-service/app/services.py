import httpx
from app.config import settings
import logging

logger = logging.getLogger(__name__)

async def check_product_stock(product_id: int, quantity: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.PRODUCT_SERVICE_URL}/api/products/check-stock/{product_id}",
                params={"quantity": quantity}
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to check product stock: {e}")
        raise

async def reduce_product_stock(product_id: int, quantity: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.PRODUCT_SERVICE_URL}/api/products/reduce-stock/{product_id}",
                params={"quantity": quantity}
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to reduce product stock: {e}")
        raise

async def get_product_details(product_id: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{settings.PRODUCT_SERVICE_URL}/api/products/{product_id}"
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to get product details: {e}")
        raise

async def process_payment(order_id: int, amount: float, user_id: int):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.PAYMENT_SERVICE_URL}/api/payments/process",
                json={
                    "order_id": order_id,
                    "amount": amount,
                    "user_id": user_id
                }
            )
            return response.json()
    except Exception as e:
        logger.error(f"Failed to process payment: {e}")
        raise
