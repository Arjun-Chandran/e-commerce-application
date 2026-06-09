from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Order
from app.schemas import OrderCreate, OrderResponse, OrderUpdate
from app.services import check_product_stock, get_product_details, process_payment, reduce_product_stock
from typing import List

router = APIRouter(prefix="/api/orders", tags=["orders"])

@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def create_order(order_data: OrderCreate, db: Session = Depends(get_db)):
    try:
        # Check product stock
        stock_check = await check_product_stock(order_data.product_id, order_data.quantity)
        if not stock_check.get("available"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product is not available in requested quantity"
            )
        
        # Get product details for price
        product = await get_product_details(order_data.product_id)
        total_price = product["price"] * order_data.quantity
        
        # Create order
        order = Order(
            user_id=order_data.user_id,
            product_id=order_data.product_id,
            quantity=order_data.quantity,
            total_price=total_price,
            status="pending",
            payment_status="pending"
        )
        db.add(order)
        db.commit()
        db.refresh(order)
        
        # Process payment
        try:
            payment_response = await process_payment(order.id, total_price, order_data.user_id)
            if payment_response.get("status") == "completed":
                order.payment_status = "completed"
                order.payment_id = payment_response.get("id")
                order.status = "confirmed"
                
                # Reduce stock
                await reduce_product_stock(order_data.product_id, order_data.quantity)
            else:
                order.payment_status = "failed"
                order.status = "cancelled"
        except Exception as e:
            order.payment_status = "failed"
            order.status = "cancelled"
            db.commit()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Payment processing failed: {str(e)}"
            )
        
        db.commit()
        db.refresh(order)
        return order
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Order creation failed: {str(e)}"
        )

@router.get("/", response_model=List[OrderResponse])
def list_orders(db: Session = Depends(get_db)):
    orders = db.query(Order).all()
    return orders

@router.get("/user/{user_id}", response_model=List[OrderResponse])
def get_user_orders(user_id: int, db: Session = Depends(get_db)):
    orders = db.query(Order).filter(Order.user_id == user_id).all()
    return orders

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    return order

@router.put("/{order_id}", response_model=OrderResponse)
def update_order(order_id: int, order_data: OrderUpdate, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    update_data = order_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    db.commit()
    db.refresh(order)
    return order

@router.get("/health", tags=["health"])
def health_check():
    return {"status": "healthy"}
