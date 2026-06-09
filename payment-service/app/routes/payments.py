from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Payment
from app.schemas import PaymentProcess, PaymentResponse
from app.payment_processor import mock_payment_processor
from typing import List

router = APIRouter(prefix="/api/payments", tags=["payments"])

@router.post("/process", response_model=dict, status_code=status.HTTP_201_CREATED)
def process_payment(payment_data: PaymentProcess, db: Session = Depends(get_db)):
    # Process payment using mock processor
    result = mock_payment_processor(
        amount=payment_data.amount,
        order_id=payment_data.order_id,
        user_id=payment_data.user_id
    )
    
    # Create payment record
    payment = Payment(
        order_id=payment_data.order_id,
        user_id=payment_data.user_id,
        amount=payment_data.amount,
        status=result["status"],
        transaction_id=result.get("transaction_id")
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    
    return {
        "id": payment.id,
        "order_id": payment.order_id,
        "status": payment.status,
        "transaction_id": payment.transaction_id,
        "message": result["message"]
    }

@router.get("/", response_model=List[PaymentResponse])
def list_payments(db: Session = Depends(get_db)):
    payments = db.query(Payment).all()
    return payments

@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(payment_id: int, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )
    return payment

@router.get("/order/{order_id}", response_model=PaymentResponse)
def get_payment_by_order(order_id: int, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(Payment.order_id == order_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )
    return payment

@router.get("/health", tags=["health"])
def health_check():
    return {"status": "healthy"}
