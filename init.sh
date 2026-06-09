#!/bin/bash

# Initialize project for first-time use
set -e

echo "=========================================="
echo "eCommerce Application - Project Initialization"
echo "=========================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✓ Docker and Docker Compose are installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created (use default values for development)"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "🔨 Building Docker images..."
docker-compose build

echo ""
echo "🚀 Starting services..."
docker-compose up -d

echo ""
echo "⏳ Waiting for services to become healthy..."
sleep 15

echo ""
echo "📊 Checking service status..."
docker-compose ps

echo ""
echo "✓ Initialization complete!"
echo ""
echo "=========================================="
echo "eCommerce Application is Ready!"
echo "=========================================="
echo ""
echo "📍 Access the following:"
echo "  - Frontend: http://localhost:8000"
echo "  - User Service API: http://localhost:8001"
echo "  - Product Service API: http://localhost:8002"
echo "  - Order Service API: http://localhost:8003"
echo "  - Payment Service API: http://localhost:8004"
echo ""
echo "📚 Documentation:"
echo "  - Quick Start: see QUICK_START.md"
echo "  - API Reference: see API_DOCUMENTATION.md"
echo "  - Deployment: see DEPLOYMENT_GUIDE.md"
echo ""
echo "🛑 To stop services: ./stop.sh or docker-compose down"
echo "📋 To view logs: docker-compose logs -f"
echo ""
