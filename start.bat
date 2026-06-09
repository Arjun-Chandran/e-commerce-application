@echo off
REM Build and start all services
echo Starting eCommerce microservices application...

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo Docker is not installed. Please install Docker first.
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

REM Build and start services
docker-compose up -d

REM Wait for services to be ready
echo Waiting for services to start...
timeout /t 10

REM Check service health
echo Checking service status...
docker-compose ps

REM Display access information
echo.
echo ==========================================
echo eCommerce Application Started Successfully!
echo ==========================================
echo.
echo Access the following services:
echo - Frontend: http://localhost:8000
echo - User Service: http://localhost:8001
echo - Product Service: http://localhost:8002
echo - Order Service: http://localhost:8003
echo - Payment Service: http://localhost:8004
echo.
echo Default MySQL Credentials:
echo - Host: localhost
echo - Port: 3306
echo - Username: root
echo - Password: ecommerce
echo.
echo To view logs: docker-compose logs -f
echo To stop services: docker-compose down
echo.
