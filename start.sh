#!/bin/bash

# Build and start all services
echo "Starting eCommerce microservices application..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Build and start services
docker-compose up -d

# Wait for services to be ready
echo "Waiting for services to start..."
sleep 10

# Check service health
echo "Checking service status..."
docker-compose ps

# Display access information
echo ""
echo "=========================================="
echo "eCommerce Application Started Successfully!"
echo "=========================================="
echo ""
echo "Access the following services:"
echo "- Frontend: http://localhost:8000"
echo "- User Service: http://localhost:8001"
echo "- Product Service: http://localhost:8002"
echo "- Order Service: http://localhost:8003"
echo "- Payment Service: http://localhost:8004"
echo ""
echo "Default MySQL Credentials:"
echo "- Host: localhost"
echo "- Port: 3306"
echo "- Username: root"
echo "- Password: ecommerce"
echo ""
echo "To view logs: docker-compose logs -f"
echo "To stop services: docker-compose down"
echo ""
