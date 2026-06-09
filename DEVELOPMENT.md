# Development Environment Setup

## Local Development Setup

### Prerequisites
- Python 3.11+
- MySQL 8.0+
- Virtual environment manager (venv or conda)

### Setup Steps

#### 1. Create Virtual Environments for Each Service

```bash
# User Service
cd user-service
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Product Service
cd ../product-service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Order Service
cd ../order-service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Payment Service
cd ../payment-service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd ../frontend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 2. Configure Local Database

MySQL must be running locally or via Docker:

```bash
# Using Docker
docker run -d \
  --name mysql-dev \
  -e MYSQL_ROOT_PASSWORD=ecommerce \
  -e MYSQL_DATABASE=ecommerce \
  -p 3306:3306 \
  mysql:8.0

# Then run the init script
docker exec -i mysql-dev mysql -u root -pecommerce < mysql/init.sql
```

#### 3. Run Services Individually

```bash
# Terminal 1: User Service
cd user-service
source venv/bin/activate
python main.py

# Terminal 2: Product Service
cd product-service
source venv/bin/activate
python main.py

# Terminal 3: Order Service
cd order-service
source venv/bin/activate
python main.py

# Terminal 4: Payment Service
cd payment-service
source venv/bin/activate
python main.py

# Terminal 5: Frontend
cd frontend
source venv/bin/activate
python main.py
```

#### 4. Update Environment Variables for Local Development

Create `.env` file in each service directory:

**user-service/.env**:
```
DATABASE_URL=mysql+mysqlconnector://root:ecommerce@localhost:3306/ecommerce_users
SECRET_KEY=dev-secret-key-not-for-production
```

**product-service/.env**:
```
DATABASE_URL=mysql+mysqlconnector://root:ecommerce@localhost:3306/ecommerce_products
```

**order-service/.env**:
```
DATABASE_URL=mysql+mysqlconnector://root:ecommerce@localhost:3306/ecommerce_orders
PRODUCT_SERVICE_URL=http://localhost:8002
PAYMENT_SERVICE_URL=http://localhost:8004
```

**payment-service/.env**:
```
DATABASE_URL=mysql+mysqlconnector://root:ecommerce@localhost:3306/ecommerce_payments
```

**frontend/.env**:
```
USER_SERVICE_URL=http://localhost:8001
PRODUCT_SERVICE_URL=http://localhost:8002
ORDER_SERVICE_URL=http://localhost:8003
PAYMENT_SERVICE_URL=http://localhost:8004
SECRET_KEY=dev-secret-key-not-for-production
```

## Development Workflow

### Code Organization
```
<service>/
├── app/
│   ├── models/       # Database models
│   ├── schemas/      # Pydantic schemas
│   ├── routes/       # API endpoints
│   ├── config.py     # Configuration
│   ├── database.py   # Database setup
│   └── __init__.py
├── main.py           # Entry point
├── requirements.txt  # Dependencies
└── Dockerfile
```

### Best Practices

#### 1. Code Style
- Use PEP 8 for Python code
- Use type hints for function arguments and return values
- Keep functions small and focused

#### 2. Database Changes
- Use Alembic for migrations (ready to implement)
- Always test migrations locally
- Document schema changes

#### 3. API Design
- Follow RESTful conventions
- Use appropriate HTTP methods
- Return consistent error responses
- Document endpoints

#### 4. Testing
Create test files for each service:

```bash
# user-service/tests/test_auth.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    response = client.post("/api/users/register", json={
        "full_name": "Test User",
        "email": "test@example.com",
        "password": "test123",
        "password_confirm": "test123"
    })
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"

def test_login_user():
    response = client.post("/api/users/login", json={
        "email": "test@example.com",
        "password": "test123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
```

Run tests:
```bash
pytest
```

### Hot Reloading

For development with auto-reload, start services with:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

## Debugging

### Using VS Code Debugger

Create `.vscode/launch.json`:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "User Service",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/user-service/main.py",
            "console": "integratedTerminal",
            "justMyCode": true
        },
        {
            "name": "Frontend",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/frontend/main.py",
            "console": "integratedTerminal",
            "justMyCode": true
        }
    ]
}
```

### Logging

All services use Python logging. To increase verbosity:

In `main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Database Debugging

```bash
# Connect to MySQL
mysql -u root -pecommerce

# Select database
USE ecommerce_users;

# Query with formatting
SELECT * FROM users\G

# Check table structure
DESCRIBE users;
```

## Code Quality Tools

### Install Development Dependencies

```bash
pip install pylint black isort mypy flake8 pytest pytest-cov
```

### Code Formatting

```bash
# Format code with black
black .

# Sort imports
isort .

# Check style
flake8 .
```

### Type Checking

```bash
mypy .
```

### Testing with Coverage

```bash
pytest --cov=app --cov-report=html
```

## Performance Development

### Database Query Optimization

```python
# Add indexes
db.execute("ALTER TABLE products ADD INDEX idx_name (name)")

# Use EXPLAIN to analyze queries
db.execute("EXPLAIN SELECT * FROM products WHERE name='Laptop'")
```

### Caching Development

Consider adding Redis:

```python
import redis

redis_client = redis.Redis(host='localhost', port=6379, db=0)

# Cache products for 1 hour
redis_client.setex('products_list', 3600, json.dumps(products))
```

## API Testing Tools

### Postman Collection

Import this into Postman:
```json
{
  "info": {
    "name": "eCommerce API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Register",
      "request": {
        "method": "POST",
        "url": "http://localhost:8001/api/users/register",
        "body": {
          "mode": "raw",
          "raw": "{\"full_name\":\"Test\",\"email\":\"test@test.com\",\"password\":\"test123\",\"password_confirm\":\"test123\"}"
        }
      }
    }
  ]
}
```

### Using HTTPie

```bash
# Install
pip install httpie

# Register
http POST http://localhost:8001/api/users/register full_name="Test" email="test@example.com" password="test123" password_confirm="test123"

# Login
http POST http://localhost:8001/api/users/login email="test@example.com" password="test123"

# List products
http http://localhost:8002/api/products/
```

## Environment-Specific Configurations

### Development
- Debug mode enabled
- Detailed logging
- Local database
- Hot reload

### Testing
- In-memory database (SQLite)
- Mocked external services
- No actual payments

### Production
- Debug mode disabled
- Minimal logging
- Remote database
- All security measures

## Documentation

### API Documentation
FastAPI automatically generates Swagger UI:
- User Service: http://localhost:8001/docs
- Product Service: http://localhost:8002/docs
- Order Service: http://localhost:8003/docs
- Payment Service: http://localhost:8004/docs

### Code Documentation
Use docstrings:

```python
def create_user(user_data: UserRegister) -> User:
    """
    Create a new user.
    
    Args:
        user_data: User registration data
        
    Returns:
        Created user object
        
    Raises:
        HTTPException: If email already exists
    """
    pass
```

## Version Control

### .gitignore Additions
Already configured in project `.gitignore`

### Commit Messages
Use conventional commits:
```
feat: add payment processing
fix: resolve stock verification issue
docs: update API documentation
test: add user registration tests
refactor: simplify order service
```

## Continuous Integration

### GitHub Actions Example

Create `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    services:
      mysql:
        image: mysql:8.0
        env:
          MYSQL_ROOT_PASSWORD: test
        options: >-
          --health-cmd="mysqladmin ping"
          --health-interval=10s
          --health-timeout=5s
          --health-retries=3

    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - run: pip install -r user-service/requirements.txt
      - run: cd user-service && pytest
```

## Troubleshooting Development

### ModuleNotFoundError
```bash
# Ensure virtual environment is activated
source venv/bin/activate
# Reinstall dependencies
pip install -r requirements.txt
```

### Port Already in Use
```bash
# Find process
lsof -i :8001
# Kill process
kill -9 <PID>
```

### Database Connection Issues
```bash
# Check MySQL is running
mysql -u root -pecommerce -e "SELECT 1"

# Check database exists
mysql -u root -pecommerce -e "SHOW DATABASES"
```

### Virtual Environment Issues
```bash
# Delete and recreate
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://www.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Python JWT](https://python-jose.readthedocs.io/)
- [MySQL Documentation](https://dev.mysql.com/doc/)
