# 🐳 Docker Setup Guide

Complete guide for containerizing and deploying the Student Performance Prediction System using Docker.

---

## 📋 Prerequisites

- **Docker**: Version 20.10 or higher
  - [Download Docker Desktop](https://www.docker.com/products/docker-desktop)
- **Docker Compose**: Version 1.29 or higher (included with Docker Desktop)
- **Git**: For cloning the repository
- **2GB+ disk space**: For Docker images and containers

### Install Docker (if not already installed)

**Windows:**
```bash
# Download Docker Desktop for Windows from:
# https://www.docker.com/products/docker-desktop

# After installation, verify:
docker --version
docker-compose --version
```

**macOS:**
```bash
# Using Homebrew
brew install docker docker-compose

# Verify installation
docker --version
docker-compose --version
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install docker.io docker-compose

# Start Docker daemon
sudo systemctl start docker

# Add user to docker group (avoid sudo)
sudo usermod -aG docker $USER
```

---

## 🚀 Quick Start with Docker Compose

The easiest way to run the application!

### Step 1: Navigate to Project Directory
```bash
cd StudentPerformance
```

### Step 2: Start the Application
```bash
# Start services and display logs
docker-compose up

# OR start in background
docker-compose up -d
```

### Step 3: Access the Application
Open your browser and go to:
```
http://localhost:5000
```

### Step 4: View Logs
```bash
# View logs from all services
docker-compose logs

# Follow logs in real-time
docker-compose logs -f app

# View logs from specific service
docker-compose logs -f app
```

### Step 5: Stop the Application
```bash
# Stop services (containers remain)
docker-compose stop

# Stop and remove containers
docker-compose down

# Stop, remove containers, and remove volumes
docker-compose down -v
```

---

## 🛠️ Docker Commands Reference

### Building Images

**Build using Docker Compose:**
```bash
docker-compose build
```

**Rebuild without cache:**
```bash
docker-compose build --no-cache
```

**Build using Docker directly:**
```bash
docker build -t student-performance:latest .
```

### Running Containers

**Using Docker Compose (Recommended):**
```bash
docker-compose up -d
```

**Using Docker directly:**
```bash
docker run -p 5000:5000 \
  -v $(pwd)/logs:/app/logs \
  -v $(pwd)/artifacts:/app/artifacts \
  --name student-performance-app \
  student-performance:latest
```

**Windows PowerShell:**
```powershell
docker run -p 5000:5000 `
  -v ${PWD}/logs:/app/logs `
  -v ${PWD}/artifacts:/app/artifacts `
  --name student-performance-app `
  student-performance:latest
```

### Managing Containers

| Command | Description |
|---------|-------------|
| `docker ps` | List running containers |
| `docker ps -a` | List all containers |
| `docker stop <container-id>` | Stop a container |
| `docker start <container-id>` | Start a container |
| `docker restart <container-id>` | Restart a container |
| `docker rm <container-id>` | Remove a container |
| `docker logs <container-id>` | View container logs |
| `docker exec <container-id> <command>` | Execute command in container |

### Managing Images

| Command | Description |
|---------|-------------|
| `docker images` | List all images |
| `docker rmi <image-id>` | Remove an image |
| `docker tag <image> <new-tag>` | Tag an image |
| `docker push <image>` | Push to registry |
| `docker pull <image>` | Pull from registry |

---

## 📊 Docker Compose File Breakdown

### Service: app
```yaml
services:
  app:
    container_name: student-performance-app  # Container name
    build:
      context: .                             # Build from current directory
      dockerfile: Dockerfile                 # Use Dockerfile
    image: student-performance:latest        # Image name and tag
    restart: unless-stopped                  # Auto-restart policy
    ports:
      - "5000:5000"                         # Map port 5000
    volumes:
      - ./logs:/app/logs                    # Persist logs
      - ./artifacts:/app/artifacts          # Persist models
    environment:
      FLASK_ENV: production                 # Flask environment
      PYTHONUNBUFFERED: "1"                 # Real-time output
```

---

## 🔧 Configuration & Customization

### Change Application Port

**In `docker-compose.yml`:**
```yaml
ports:
  - "8000:5000"  # Host:Container - Access at http://localhost:8000
```

**Using Docker directly:**
```bash
docker run -p 8000:5000 student-performance:latest
```

### Increase Memory Limit

**In `docker-compose.yml`:**
```yaml
deploy:
  resources:
    limits:
      memory: 1024M  # Increase to 1GB
```

### Add Environment Variables

**In `docker-compose.yml`:**
```yaml
environment:
  FLASK_ENV: production
  LOG_LEVEL: DEBUG
  CUSTOM_VAR: value
```

### Enable Development Mode

**In `docker-compose.yml`:**
```yaml
environment:
  FLASK_DEBUG: "True"  # Enable debug mode
volumes:
  - .:/app             # Mount entire directory (hot-reload)
```

---

## 📈 Monitoring & Logging

### View Container Status
```bash
docker-compose ps
```

### Real-time Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f app

# Last 50 lines
docker-compose logs --tail=50 app
```

### Container Statistics
```bash
# CPU, Memory, Network usage
docker stats student-performance-app
```

### Health Check Status
```bash
docker-compose ps

# Shows:
# STATUS: Up 5 minutes (healthy)
# STATUS: Up 2 minutes (unhealthy)
```

---

## 🐛 Troubleshooting

### Issue: Port Already in Use
```bash
# Check what's using port 5000
netstat -ano | findstr :5000  # Windows
lsof -i :5000                 # macOS/Linux

# Change port in docker-compose.yml
# ports:
#   - "8000:5000"
```

### Issue: Container Won't Start
```bash
# View detailed logs
docker-compose logs app

# Rebuild image
docker-compose build --no-cache

# Start with verbose output
docker-compose up --no-detach
```

### Issue: "Module not found" Error
```bash
# Rebuild image to reinstall dependencies
docker-compose build --no-cache

# Verify requirements.txt exists
ls requirements.txt
```

### Issue: Model File Not Found
```bash
# Check if artifacts directory exists
ls -la artifacts/

# Verify volume mount in docker-compose.yml
docker-compose exec app ls -la /app/artifacts/
```

### Issue: Permission Denied
```bash
# On Linux, you might need sudo
sudo docker-compose up

# OR add user to docker group
sudo usermod -aG docker $USER
```

### Issue: Disk Space Full
```bash
# Clean up Docker images and containers
docker system prune -a

# Clean up volumes
docker volume prune
```

---

## 🔐 Security Best Practices

### 1. Run as Non-Root User
✅ **Already configured in Dockerfile:**
```dockerfile
RUN useradd -m -u 1000 appuser
USER appuser
```

### 2. Use Environment Variables for Secrets
```bash
# Don't hardcode secrets in Dockerfile
# Use environment variables instead

# In docker-compose.yml:
environment:
  DATABASE_PASSWORD: ${DB_PASSWORD}

# Or create .env file:
echo "DB_PASSWORD=secret" > .env
```

### 3. Limit Container Resources
```yaml
# Already configured in docker-compose.yml
deploy:
  resources:
    limits:
      cpus: '1'
      memory: 512M
```

### 4. Keep Base Image Updated
```bash
# Regularly rebuild to get latest security patches
docker-compose build --no-cache
```

### 5. Use Health Checks
```yaml
# Already configured to detect unhealthy containers
healthcheck:
  test: ["CMD", "python", "-c", "import urllib.request; ..."]
  interval: 30s
```

---

## 🚢 Deployment to Production

### Docker Hub
```bash
# Login to Docker Hub
docker login

# Tag image
docker tag student-performance:latest yourusername/student-performance:latest

# Push to Docker Hub
docker push yourusername/student-performance:latest
```

### Deploy on Server
```bash
# Pull image
docker pull yourusername/student-performance:latest

# Run with production settings
docker run -d \
  -p 80:5000 \
  --restart always \
  --name student-performance \
  yourusername/student-performance:latest
```

### Using Docker Swarm
```bash
# Initialize swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.yml student-performance

# View services
docker service ls
```

### Using Kubernetes
```bash
# Convert docker-compose to Kubernetes manifests
kompose convert -f docker-compose.yml

# Deploy to Kubernetes cluster
kubectl apply -f student-performance-app-service.yaml
```

---

## 📦 Image Size Optimization

### Current Size Analysis
```bash
docker images student-performance:latest

# Check layer sizes
docker history student-performance:latest
```

### Optimization Tips
1. Use slim base image (already used in Dockerfile)
2. Combine RUN commands to reduce layers
3. Clean up package manager cache
4. Remove unnecessary files with .dockerignore
5. Use multi-stage builds for complex applications

---

## ✅ Verification Checklist

After deployment, verify:
- ✅ Container is running: `docker-compose ps`
- ✅ Application responds: `http://localhost:5000`
- ✅ Health check passes: `docker-compose ps` shows "healthy"
- ✅ Logs are clean: `docker-compose logs app | grep -i error`
- ✅ Volumes are mounted: `docker-compose exec app ls -la /app/logs`
- ✅ Models load correctly: Try making a prediction
- ✅ Dataset loads: Visit `/data` page

---

## 🆘 Getting Help

### View Logs
```bash
docker-compose logs -f app
```

### Execute Commands in Container
```bash
# Start Python shell
docker-compose exec app python

# Check Python version
docker-compose exec app python --version

# Run custom command
docker-compose exec app python -c "import pandas; print(pandas.__version__)"
```

### Inspect Container
```bash
# View container details
docker-compose exec app ls -la /app

# Check environment variables
docker-compose exec app env

# View running processes
docker-compose exec app ps aux
```

---

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Python Docker Best Practices](https://docs.docker.com/language/python/build-images/)

---

## 📝 Summary

| Task | Command |
|------|---------|
| Start app | `docker-compose up -d` |
| Stop app | `docker-compose down` |
| View logs | `docker-compose logs -f` |
| Rebuild | `docker-compose build --no-cache` |
| Check status | `docker-compose ps` |
| Execute command | `docker-compose exec app <cmd>` |

---

**Last Updated:** September 1, 2026  
**Status:** Production Ready
