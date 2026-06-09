# API Documentation

## Overview
This document provides comprehensive API documentation for the eCommerce microservices application.

## Authentication

### JWT Authentication
Most endpoints require JWT authentication via Bearer token in the Authorization header:

```
Authorization: Bearer <token>
```

Tokens are obtained through the login endpoint and stored in cookies for web clients.

## User Service API

### Base URL
```
http://localhost:8001/api/users
```

### Endpoints

#### 1. Register User
- **Method**: POST
- **Endpoint**: `/register`
- **Content-Type**: application/json

**Request Body**:
```json
{
  "full_name": "John Doe",
  "email": "john@example.com",
  "password": "password123",
  "password_confirm": "password123"
}
```

**Response (201)**:
```json
{
  "id": 1,
  "full_name": "John Doe",
  "email": "john@example.com",
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 2. Login User
- **Method**: POST
- **Endpoint**: `/login`
- **Content-Type**: application/json

**Request Body**:
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

**Response (200)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": 1,
  "email": "john@example.com"
}
```

---

#### 3. Verify Token
- **Method**: POST
- **Endpoint**: `/verify-token`
- **Query Parameters**: `token=<token>`

**Response (200)**:
```json
{
  "valid": true,
  "user_id": "1"
}
```

---

#### 4. Get User Profile
- **Method**: GET
- **Endpoint**: `/profile/{user_id}`

**Response (200)**:
```json
{
  "id": 1,
  "full_name": "John Doe",
  "email": "john@example.com",
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 5. Health Check
- **Method**: GET
- **Endpoint**: `/health`

**Response (200)**:
```json
{
  "status": "healthy"
}
```

---

## Product Service API

### Base URL
```
http://localhost:8002/api/products
```

### Endpoints

#### 1. List All Products
- **Method**: GET
- **Endpoint**: `/`

**Response (200)**:
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop with 16GB RAM",
    "price": 999.99,
    "stock_quantity": 50,
    "created_at": "2024-01-15T10:30:00"
  },
  ...
]
```

---

#### 2. Create Product
- **Method**: POST
- **Endpoint**: `/`
- **Content-Type**: application/json

**Request Body**:
```json
{
  "name": "Keyboard",
  "description": "Mechanical keyboard with RGB lighting",
  "price": 89.99,
  "stock_quantity": 75
}
```

**Response (201)**:
```json
{
  "id": 11,
  "name": "Keyboard",
  "description": "Mechanical keyboard with RGB lighting",
  "price": 89.99,
  "stock_quantity": 75,
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 3. Get Product Details
- **Method**: GET
- **Endpoint**: `/{product_id}`

**Response (200)**:
```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High-performance laptop with 16GB RAM",
  "price": 999.99,
  "stock_quantity": 50,
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 4. Update Product
- **Method**: PUT
- **Endpoint**: `/{product_id}`
- **Content-Type**: application/json

**Request Body**:
```json
{
  "stock_quantity": 45
}
```

**Response (200)**:
```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High-performance laptop with 16GB RAM",
  "price": 999.99,
  "stock_quantity": 45,
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 5. Delete Product
- **Method**: DELETE
- **Endpoint**: `/{product_id}`

**Response (204)**: No content

---

#### 6. Check Stock
- **Method**: POST
- **Endpoint**: `/check-stock/{product_id}`
- **Query Parameters**: `quantity=<number>`

**Response (200)**:
```json
{
  "product_id": 1,
  "available": true,
  "stock_quantity": 50,
  "requested_quantity": 5
}
```

---

#### 7. Reduce Stock
- **Method**: POST
- **Endpoint**: `/reduce-stock/{product_id}`
- **Query Parameters**: `quantity=<number>`

**Response (200)**:
```json
{
  "product_id": 1,
  "new_stock": 45
}
```

---

#### 8. Health Check
- **Method**: GET
- **Endpoint**: `/health`

**Response (200)**:
```json
{
  "status": "healthy"
}
```

---

## Order Service API

### Base URL
```
http://localhost:8003/api/orders
```

### Endpoints

#### 1. Create Order
- **Method**: POST
- **Endpoint**: `/`
- **Content-Type**: application/json

**Request Body**:
```json
{
  "user_id": 1,
  "product_id": 1,
  "quantity": 2
}
```

**Response (201)**:
```json
{
  "id": 1,
  "user_id": 1,
  "product_id": 1,
  "quantity": 2,
  "total_price": 1999.98,
  "status": "confirmed",
  "payment_status": "completed",
  "payment_id": 1,
  "notes": null,
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 2. List All Orders
- **Method**: GET
- **Endpoint**: `/`

**Response (200)**:
```json
[
  {
    "id": 1,
    "user_id": 1,
    "product_id": 1,
    "quantity": 2,
    "total_price": 1999.98,
    "status": "confirmed",
    "payment_status": "completed",
    "payment_id": 1,
    "notes": null,
    "created_at": "2024-01-15T10:30:00"
  },
  ...
]
```

---

#### 3. Get User Orders
- **Method**: GET
- **Endpoint**: `/user/{user_id}`

**Response (200)**:
```json
[
  {
    "id": 1,
    "user_id": 1,
    "product_id": 1,
    "quantity": 2,
    "total_price": 1999.98,
    "status": "confirmed",
    "payment_status": "completed",
    "payment_id": 1,
    "notes": null,
    "created_at": "2024-01-15T10:30:00"
  }
]
```

---

#### 4. Get Order Details
- **Method**: GET
- **Endpoint**: `/{order_id}`

**Response (200)**:
```json
{
  "id": 1,
  "user_id": 1,
  "product_id": 1,
  "quantity": 2,
  "total_price": 1999.98,
  "status": "confirmed",
  "payment_status": "completed",
  "payment_id": 1,
  "notes": null,
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 5. Update Order
- **Method**: PUT
- **Endpoint**: `/{order_id}`
- **Content-Type**: application/json

**Request Body**:
```json
{
  "status": "shipped",
  "notes": "Order shipped via FedEx"
}
```

**Response (200)**:
```json
{
  "id": 1,
  "user_id": 1,
  "product_id": 1,
  "quantity": 2,
  "total_price": 1999.98,
  "status": "shipped",
  "payment_status": "completed",
  "payment_id": 1,
  "notes": "Order shipped via FedEx",
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 6. Health Check
- **Method**: GET
- **Endpoint**: `/health`

**Response (200)**:
```json
{
  "status": "healthy"
}
```

---

## Payment Service API

### Base URL
```
http://localhost:8004/api/payments
```

### Endpoints

#### 1. Process Payment
- **Method**: POST
- **Endpoint**: `/process`
- **Content-Type**: application/json

**Request Body**:
```json
{
  "order_id": 1,
  "user_id": 1,
  "amount": 1999.98
}
```

**Response (201)**:
```json
{
  "id": 1,
  "order_id": 1,
  "status": "completed",
  "transaction_id": "ABC123XYZ789",
  "message": "Payment processed successfully"
}
```

---

#### 2. List All Payments
- **Method**: GET
- **Endpoint**: `/`

**Response (200)**:
```json
[
  {
    "id": 1,
    "order_id": 1,
    "user_id": 1,
    "amount": 1999.98,
    "status": "completed",
    "transaction_id": "ABC123XYZ789",
    "created_at": "2024-01-15T10:30:00"
  },
  ...
]
```

---

#### 3. Get Payment Details
- **Method**: GET
- **Endpoint**: `/{payment_id}`

**Response (200)**:
```json
{
  "id": 1,
  "order_id": 1,
  "user_id": 1,
  "amount": 1999.98,
  "status": "completed",
  "transaction_id": "ABC123XYZ789",
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 4. Get Payment by Order
- **Method**: GET
- **Endpoint**: `/order/{order_id}`

**Response (200)**:
```json
{
  "id": 1,
  "order_id": 1,
  "user_id": 1,
  "amount": 1999.98,
  "status": "completed",
  "transaction_id": "ABC123XYZ789",
  "created_at": "2024-01-15T10:30:00"
}
```

---

#### 5. Health Check
- **Method**: GET
- **Endpoint**: `/health`

**Response (200)**:
```json
{
  "status": "healthy"
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Passwords do not match"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid email or password"
}
```

### 404 Not Found
```json
{
  "detail": "Product not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Testing with cURL

### Register User
```bash
curl -X POST http://localhost:8001/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "John Doe",
    "email": "john@example.com",
    "password": "password123",
    "password_confirm": "password123"
  }'
```

### Login User
```bash
curl -X POST http://localhost:8001/api/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

### List Products
```bash
curl http://localhost:8002/api/products/
```

### Create Order
```bash
curl -X POST http://localhost:8003/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "product_id": 1,
    "quantity": 2
  }'
```

### Process Payment
```bash
curl -X POST http://localhost:8004/api/payments/process \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": 1,
    "user_id": 1,
    "amount": 1999.98
  }'
```
