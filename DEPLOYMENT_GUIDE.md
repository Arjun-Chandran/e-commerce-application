# Deployment Guide

## Production Deployment

### Prerequisites
- Docker and Docker Compose installed
- Linux server or cloud instance
- At least 2GB RAM
- 10GB disk space

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd e-commerce-application
```

### Step 2: Configure Environment Variables
Create a `.env` file with production settings:

```bash
cp .env.example .env
```

Edit `.env` with your production values:

```env
# Change these for production
MYSQL_ROOT_PASSWORD=your-strong-password
SECRET_KEY=your-very-long-secret-key-with-special-characters

# Update service URLs for your domain
USER_SERVICE_URL=https://api.yourdomain.com/users
PRODUCT_SERVICE_URL=https://api.yourdomain.com/products
ORDER_SERVICE_URL=https://api.yourdomain.com/orders
PAYMENT_SERVICE_URL=https://api.yourdomain.com/payments
```

### Step 3: Update Docker Compose for Production
Edit `docker-compose.yml`:

1. Remove port mappings or restrict them:
```yaml
# Instead of exposing all ports
ports:
  - "127.0.0.1:8000:8000"  # Only localhost
```

2. Add resource limits:
```yaml
services:
  mysql:
    ...
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
```

3. Enable restart policies:
```yaml
restart_policy:
  condition: on-failure
  delay: 5s
  max_attempts: 3
```

### Step 4: Configure SSL/TLS
Use Nginx as a reverse proxy with SSL:

Create `nginx.conf`:

```nginx
upstream frontend {
    server frontend:8000;
}

upstream user_service {
    server user-service:8001;
}

upstream product_service {
    server product-service:8002;
}

upstream order_service {
    server order-service:8003;
}

upstream payment_service {
    server payment-service:8004;
}

server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/ssl/certs/yourdomain.crt;
    ssl_certificate_key /etc/ssl/private/yourdomain.key;

    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    client_max_body_size 10M;

    location / {
        proxy_pass http://frontend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api/users {
        proxy_pass http://user_service;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api/products {
        proxy_pass http://product_service;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api/orders {
        proxy_pass http://order_service;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api/payments {
        proxy_pass http://payment_service;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Add Nginx to docker-compose.yml:

```yaml
services:
  nginx:
    image: nginx:latest
    container_name: nginx-proxy
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf
      - /etc/ssl/certs:/etc/ssl/certs
      - /etc/ssl/private:/etc/ssl/private
    depends_on:
      - frontend
      - user-service
      - product-service
      - order-service
      - payment-service
    networks:
      - ecommerce-network
    restart: unless-stopped
```

### Step 5: Database Backup Strategy
Create a backup script (`backup.sh`):

```bash
#!/bin/bash

BACKUP_DIR="/backups/ecommerce"
BACKUP_DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup MySQL
docker exec mysql-db mysqldump -u root -p$MYSQL_ROOT_PASSWORD --all-databases > \
    $BACKUP_DIR/ecommerce_backup_$BACKUP_DATE.sql

# Compress backup
gzip $BACKUP_DIR/ecommerce_backup_$BACKUP_DATE.sql

# Keep only last 30 days of backups
find $BACKUP_DIR -type f -mtime +30 -delete

echo "Backup completed: $BACKUP_DIR/ecommerce_backup_$BACKUP_DATE.sql.gz"
```

Schedule with cron:
```bash
0 2 * * * /path/to/backup.sh
```

### Step 6: Monitoring and Logging
Install Docker logging driver for centralized logging:

Edit `docker-compose.yml`:

```yaml
services:
  user-service:
    ...
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

### Step 7: Start Production Deployment
```bash
docker-compose up -d
```

### Step 8: Verify Services
```bash
docker-compose ps
```

Check logs:
```bash
docker-compose logs -f
```

## Security Recommendations

### 1. Network Security
- Use firewall rules to restrict port access
- Only expose ports 80 and 443
- Use VPC/private networks for inter-service communication

### 2. Secrets Management
- Use environment variables for secrets
- Consider using Docker Secrets or HashiCorp Vault
- Never commit secrets to version control

### 3. Database Security
- Change default MySQL password
- Use strong, unique passwords
- Enable MySQL user authentication
- Regular backups and test restores

### 4. API Security
- Implement rate limiting
- Use HTTPS/TLS for all communications
- Implement CORS policies correctly
- Add API authentication/authorization

### 5. Container Security
- Keep base images updated
- Scan images for vulnerabilities
- Use non-root user in containers
- Implement resource limits

### 6. Application Security
- Keep dependencies updated
- Regular security audits
- Implement input validation
- Use parameterized queries

## Monitoring Setup

### Health Checks
All services include health check endpoints:
```bash
curl http://localhost:8000/health  # Frontend
curl http://localhost:8001/api/users/health  # User Service
curl http://localhost:8002/api/products/health  # Product Service
curl http://localhost:8003/api/orders/health  # Order Service
curl http://localhost:8004/api/payments/health  # Payment Service
```

### Setting Up Prometheus
Create `prometheus.yml`:

```yaml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'ecommerce'
    static_configs:
      - targets: ['localhost:8000', 'localhost:8001', 'localhost:8002', 'localhost:8003', 'localhost:8004']
```

### Setting Up Grafana
Add Prometheus as data source and create dashboards for monitoring service metrics.

## Scaling Considerations

### Horizontal Scaling
```yaml
services:
  product-service:
    deploy:
      replicas: 3
  order-service:
    deploy:
      replicas: 3
```

Use load balancer in front of replicated services.

### Caching
Consider adding Redis:
```yaml
services:
  redis:
    image: redis:latest
    ports:
      - "6379:6379"
    networks:
      - ecommerce-network
```

### Database Optimization
- Add indexes for frequently queried columns
- Implement query caching
- Consider database replication for high availability

## Troubleshooting

### Service Not Starting
```bash
docker-compose logs <service-name>
```

### Database Connection Issues
```bash
docker exec mysql-db mysql -u root -p$MYSQL_ROOT_PASSWORD -e "SELECT 1"
```

### Port Already in Use
```bash
# Find process using port
sudo lsof -i :<port>
# Kill process
kill -9 <pid>
```

### High Memory Usage
```bash
docker stats
docker-compose down
docker system prune -a
```

## Maintenance

### Regular Updates
```bash
# Update Docker images
docker-compose pull
docker-compose up -d
```

### Database Maintenance
```bash
# Run MySQL optimization
docker exec mysql-db mysqlcheck -u root -p$MYSQL_ROOT_PASSWORD --all-databases -o
```

### Log Rotation
Already configured in docker-compose.yml with JSON file logging driver.

## Recovery Procedures

### Database Recovery
```bash
# Restore from backup
docker exec -i mysql-db mysql -u root -p$MYSQL_ROOT_PASSWORD < ecommerce_backup.sql
```

### Container Recovery
Services are configured to restart on failure automatically.
