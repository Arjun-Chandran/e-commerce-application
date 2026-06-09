@echo off
REM Initialize project for first-time use

setlocal enabledelayedexpansion

echo.
echo ==========================================
echo eCommerce Application - Project Initialization
echo ==========================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not installed. Please install Docker first.
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

echo ✓ Docker and Docker Compose are installed
echo.

REM Create .env file if it doesn't exist
if not exist .env (
    echo 📝 Creating .env file from template...
    copy .env.example .env
    echo ✓ .env file created (use default values for development)
) else (
    echo ✓ .env file already exists
)

echo.
echo 🔨 Building Docker images...
docker-compose build

echo.
echo 🚀 Starting services...
docker-compose up -d

echo.
echo ⏳ Waiting for services to become healthy...
timeout /t 15

echo.
echo 📊 Checking service status...
docker-compose ps

echo.
echo ✓ Initialization complete!
echo.
echo ==========================================
echo eCommerce Application is Ready!
echo ==========================================
echo.
echo 📍 Access the following:
echo   - Frontend: http://localhost:8000
echo   - User Service API: http://localhost:8001
echo   - Product Service API: http://localhost:8002
echo   - Order Service API: http://localhost:8003
echo   - Payment Service API: http://localhost:8004
echo.
echo 📚 Documentation:
echo   - Quick Start: see QUICK_START.md
echo   - API Reference: see API_DOCUMENTATION.md
echo   - Deployment: see DEPLOYMENT_GUIDE.md
echo.
echo 🛑 To stop services: stop.bat or docker-compose down
echo 📋 To view logs: docker-compose logs -f
echo.
