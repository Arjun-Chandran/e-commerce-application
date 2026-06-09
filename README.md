# eCommerce Microservices Application

A complete microservices-based e-commerce application built with FastAPI, MySQL, and Docker.

## Architecture

![eCommerce Microservices Application](images/image.png)

The application consists of the following services:

- **Frontend**: Web interface built with FastAPI, Jinja2 templates, and Bootstrap
- **User Service**: User authentication and management (JWT-based)
- **Product Service**: Product catalog management
- **Order Service**: Order processing and management
- **Payment Service**: Payment processing (mock payment processor)
- **MySQL**: Database for all services

## Services

### Frontend Service (Port 8000)
- Home page
- User registration and login
- Product browsing
- Dashboard with order history
- Product details and ordering

### User Service (Port 8001)
- User registration with password hashing
- User login with JWT token generation
- User profile management
- JWT token verification

### Product Service (Port 8002)
- Create, read, update, delete products
- List all products
- Check product stock
- Reduce product stock

### Order Service (Port 8003)
- Create orders
- Verify user authentication
- Check product availability
- Process payments
- View order history

### Payment Service (Port 8004)
- Mock payment processing (80% success rate)
- Payment status tracking
- Transaction ID generation

## Project Structure

```
ecommerce-microservices/
├── user-service/
│   ├── app/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   └── __init__.py
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── product-service/
│   ├── app/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   ├── config.py
│   │   ├── database.py
│   │   └── __init__.py
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── order-service/
│   ├── app/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── services.py
│   │   └── __init__.py
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── payment-service/
│   ├── app/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── payment_processor.py
│   │   └── __init__.py
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app/
│   │   ├── templates/
│   │   │   ├── base.html
│   │   │   ├── home.html
│   │   │   ├── register.html
│   │   │   ├── login.html
│   │   │   ├── dashboard.html
│   │   │   ├── products.html
│   │   │   └── product_detail.html
│   │   ├── static/
│   │   │   └── css/
│   │   │       └── style.css
│   │   ├── config.py
│   │   ├── services.py
│   │   └── __init__.py
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── mysql/
│   └── init.sql
├── docker-compose.yml
└── README.md
```

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Running the Application

1. Clone or navigate to the project directory:
```bash
cd e-commerce-application
```

2. Build and start all services:
```bash
docker-compose up -d
```

3. Wait for all services to start (MySQL usually takes a few seconds to initialize):
```bash
docker-compose ps
```

4. Access the application:
- Frontend: http://localhost:8000
- User Service API: http://localhost:8001
- Product Service API: http://localhost:8002
- Order Service API: http://localhost:8003
- Payment Service API: http://localhost:8004

## Features

### User Management
- User registration with email validation
- Password hashing using bcrypt
- JWT-based authentication
- Session management via cookies
- User profile viewing

### Product Management
- Browse all products
- View product details
- Check product availability
- Real-time stock updates

### Order Processing
- Place orders for available products
- Automatic stock verification
- Payment processing
- Order history tracking
- Order status management

### Payment Processing
- Mock payment gateway (80% success rate for testing)
- Transaction ID generation
- Payment status tracking
- Integration with order service

## API Endpoints

### User Service
- POST `/api/users/register` - Register new user
- POST `/api/users/login` - Login user
- POST `/api/users/verify-token` - Verify JWT token
- GET `/api/users/profile/{user_id}` - Get user profile
- GET `/api/users/health` - Health check

### Product Service
- GET `/api/products/` - List all products
- POST `/api/products/` - Create product
- GET `/api/products/{product_id}` - Get product details
- PUT `/api/products/{product_id}` - Update product
- DELETE `/api/products/{product_id}` - Delete product
- POST `/api/products/check-stock/{product_id}` - Check stock
- POST `/api/products/reduce-stock/{product_id}` - Reduce stock
- GET `/api/products/health` - Health check

### Order Service
- GET `/api/orders/` - List all orders
- POST `/api/orders/` - Create order
- GET `/api/orders/{order_id}` - Get order details
- GET `/api/orders/user/{user_id}` - Get user orders
- PUT `/api/orders/{order_id}` - Update order
- GET `/api/orders/health` - Health check

### Payment Service
- POST `/api/payments/process` - Process payment
- GET `/api/payments/` - List all payments
- GET `/api/payments/{payment_id}` - Get payment details
- GET `/api/payments/order/{order_id}` - Get payment by order
- GET `/api/payments/health` - Health check

## Database Schema

### Users Table
- id (Primary Key)
- full_name
- email (Unique)
- password_hash
- created_at
- updated_at

### Products Table
- id (Primary Key)
- name
- description
- price
- stock_quantity
- created_at
- updated_at

### Orders Table
- id (Primary Key)
- user_id (Foreign Key)
- product_id
- quantity
- total_price
- status
- payment_status
- payment_id
- notes
- created_at
- updated_at

### Payments Table
- id (Primary Key)
- order_id (Foreign Key)
- user_id (Foreign Key)
- amount
- status
- transaction_id
- created_at
- updated_at

## Technologies Used

- **Backend Framework**: FastAPI
- **Web Server**: Uvicorn
- **Database**: MySQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT (Python-Jose)
- **Password Hashing**: Bcrypt
- **Frontend Template Engine**: Jinja2
- **Frontend Styling**: Bootstrap 5
- **HTTP Client**: HTTPX (for microservice communication)
- **Containerization**: Docker & Docker Compose

## Stopping the Application

```bash
docker-compose down
```

To remove all data:
```bash
docker-compose down -v
```

## Environment Variables

Key environment variables can be configured in `docker-compose.yml`:

- `DATABASE_URL`: MySQL connection string
- `SECRET_KEY`: JWT secret key (change in production)
- `USER_SERVICE_URL`: User service URL
- `PRODUCT_SERVICE_URL`: Product service URL
- `ORDER_SERVICE_URL`: Order service URL
- `PAYMENT_SERVICE_URL`: Payment service URL

## Default Test Credentials

After starting the application, you can register a new account through the web interface.

## Testing

1. Open http://localhost:8000
2. Click "Register" and create a new account
3. Login with your credentials
4. Browse products
5. Place an order
6. View your orders in the dashboard

## Future Enhancements

- Real payment gateway integration (Stripe, PayPal)
- Email notifications
- Admin dashboard
- Order tracking
- Product reviews and ratings
- Shopping cart functionality
- Inventory management
- Discount codes and promotions
- User roles and permissions
- API rate limiting
- Caching with Redis
- Message queues with RabbitMQ

## Troubleshooting

### MySQL Connection Error
- Ensure MySQL is running and healthy: `docker-compose ps`
- Wait a few seconds for MySQL to initialize

### Service Connection Errors
- Check if all services are running: `docker-compose ps`
- View logs: `docker-compose logs <service-name>`

### Port Already in Use
- Change the port mappings in `docker-compose.yml`
- Or stop any services using those ports

## License

This project is provided as-is for educational purposes.
