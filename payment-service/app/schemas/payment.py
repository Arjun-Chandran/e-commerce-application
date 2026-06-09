from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PaymentProcess(BaseModel):
    order_id: int
    user_id: int
    amount: float

class PaymentResponse(BaseModel):
    id: int
    order_id: int
    user_id: int
    amount: float
    status: str
    transaction_id: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True
