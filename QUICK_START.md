# Quick Start Guide

## Prerequisites
- Docker installed
- Docker Compose installed
- Git (optional)

## Installation & Running

### Option 1: On Linux/Mac
```bash
cd e-commerce-application
chmod +x start.sh stop.sh
./start.sh
```

### Option 2: On Windows
```cmd
cd e-commerce-application
start.bat
```

### Option 3: Manual Docker Compose
```bash
cd e-commerce-application
docker-compose up -d
```

## Wait for Services to Start
Allow 10-15 seconds for MySQL to initialize and all services to become ready.

## Access the Application

- **Frontend**: http://localhost:8000
- **User Service API**: http://localhost:8001
- **Product Service API**: http://localhost:8002
- **Order Service API**: http://localhost:8003
- **Payment Service API**: http://localhost:8004

## First Steps

### 1. Register Account
- Visit http://localhost:8000
- Click "Register"
- Fill in your details
- Submit

### 2. Login
- Click "Login"
- Enter your email and password
- Click "Login"

### 3. Browse Products
- Click "Products" in the navigation
- View all available products
- Click on any product to see details

### 4. Place Order
- Click on a product
- Enter quantity
- Click "Place Order"
- Check your dashboard for order status

### 5. View Dashboard
- After login, click "Dashboard"
- See your profile information
- View your order history
- Browse featured products

## Sample Test Data

The database is automatically populated with sample products:
1. Laptop - $999.99
2. Wireless Mouse - $29.99
3. USB-C Cable - $14.99
4. Monitor - $349.99
5. Keyboard - $89.99
6. Headphones - $199.99
7. Webcam - $59.99
8. Phone Stand - $19.99
9. USB Hub - $39.99
10. Screen Protector - $9.99

## Stopping Services

### On Linux/Mac
```bash
./stop.sh
```

### On Windows
```cmd
stop.bat
```

### Manual
```bash
docker-compose down
```

## Common Issues

### Port Already in Use
- Change port in docker-compose.yml
- Or stop services using that port

### MySQL Connection Error
- Wait 10-15 seconds for MySQL to initialize
- Check: `docker-compose ps` - all should be "Up"
- View logs: `docker-compose logs mysql`

### Service Not Starting
- Check logs: `docker-compose logs <service-name>`
- Ensure 2GB+ RAM available
- Try: `docker-compose restart`

## Docker Commands Reference

```bash
# View all running containers
docker-compose ps

# View logs for a service
docker-compose logs <service-name>

# Follow logs in real-time
docker-compose logs -f

# Restart a service
docker-compose restart <service-name>

# Stop all services
docker-compose down

# Remove all volumes (including database)
docker-compose down -v

# View resource usage
docker stats

# Execute command in container
docker exec <container-name> <command>
```

## Testing the APIs

### Test with cURL

#### Register User
```bash
curl -X POST http://localhost:8001/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Test User",
    "email": "test@example.com",
    "password": "test123",
    "password_confirm": "test123"
  }'
```

#### Login
```bash
curl -X POST http://localhost:8001/api/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test123"
  }'
```

#### List Products
```bash
curl http://localhost:8002/api/products/
```

#### Get Product
```bash
curl http://localhost:8002/api/products/1
```

#### Health Checks
```bash
curl http://localhost:8001/api/users/health
curl http://localhost:8002/api/products/health
curl http://localhost:8003/api/orders/health
curl http://localhost:8004/api/payments/health
```

## Database Access

### Connect to MySQL
```bash
docker exec -it mysql-db mysql -u root -p

# Enter password: ecommerce
```

### Query Databases
```sql
-- List all databases
SHOW DATABASES;

-- Use specific database
USE ecommerce_users;

-- Show tables
SHOW TABLES;

-- Query data
SELECT * FROM users;
SELECT * FROM products;
SELECT * FROM orders;
SELECT * FROM payments;
```

## Performance Tips

1. **Allocate sufficient resources** to Docker:
   - Minimum 2GB RAM
   - Minimum 2 CPU cores

2. **Monitor services**:
   ```bash
   docker stats
   ```

3. **Clean up unused images**:
   ```bash
   docker system prune
   ```

4. **Rebuild images** if making code changes:
   ```bash
   docker-compose build --no-cache
   docker-compose up -d
   ```

## Next Steps

- Read [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for detailed API information
- Read [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for production deployment
- Check [README.md](README.md) for complete project information

## Support

For issues:
1. Check logs: `docker-compose logs`
2. Verify all services: `docker-compose ps`
3. Review API_DOCUMENTATION.md
4. Check DEPLOYMENT_GUIDE.md troubleshooting section

## Project Structure

```
e-commerce-application/
├── frontend/              # Web UI
├── user-service/         # User management & auth
├── product-service/      # Product catalog
├── order-service/        # Order processing
├── payment-service/      # Payment processing
├── mysql/                # Database
├── docker-compose.yml    # Service orchestration
├── README.md             # Project info
├── API_DOCUMENTATION.md  # API reference
├── DEPLOYMENT_GUIDE.md   # Production deployment
└── QUICK_START.md        # This file
```

Enjoy using the eCommerce Application! 🚀
