#!/bin/bash

# Stop and remove all containers and volumes
echo "Stopping eCommerce microservices application..."

docker-compose down

echo "Stopped all services."
echo "To remove all data (including database), run: docker-compose down -v"
