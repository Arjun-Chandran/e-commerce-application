import random
import string
import logging

logger = logging.getLogger(__name__)

def generate_transaction_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=16))

def mock_payment_processor(amount: float, order_id: int, user_id: int) -> dict:
    # Mock payment processing - 80% success rate
    success = random.random() < 0.8
    
    transaction_id = generate_transaction_id()
    
    if success:
        logger.info(f"Payment processed successfully: Order {order_id}, Amount {amount}, TransactionID {transaction_id}")
        return {
            "status": "completed",
            "transaction_id": transaction_id,
            "message": "Payment processed successfully"
        }
    else:
        logger.warning(f"Payment processing failed: Order {order_id}, Amount {amount}")
        return {
            "status": "failed",
            "transaction_id": None,
            "message": "Payment processing failed"
        }
