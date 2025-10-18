# Docker Deployment Guide for Image Combiner

## Prerequisites

- Docker installed on your system
- Docker Compose (usually comes with Docker Desktop)
- Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

## Quick Start

### 1. Clone/Navigate to the Project Directory

```bash
cd d:\Coding\image_combiner
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root:

```bash
# On Windows PowerShell
Copy-Item .env.example .env

# On Linux/Mac
cp .env.example .env
```

Edit `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

### 3. Build and Run with Docker Compose

```bash
# Build and start the container
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the container
docker-compose down
```

The application will be available at: **http://localhost:7860**

## Alternative: Using Docker Directly

### Build the Image

```bash
docker build -t image-combiner:latest .
```

### Run the Container

```bash
docker run -d \
  --name image-combiner \
  -p 7860:7860 \
  -e GEMINI_API_KEY=your_api_key_here \
  image-combiner:latest
```

## Development Mode

For development with live code updates:

```bash
# The docker-compose.yml already includes volume mounts for app.py and image_combiner.py
docker-compose up
```

Any changes to `app.py` or `image_combiner.py` will be reflected immediately (may need to restart Gradio).

## Docker Commands Reference

### Build
```bash
# Build the image
docker-compose build

# Build without cache
docker-compose build --no-cache
```

### Run
```bash
# Start in background
docker-compose up -d

# Start with logs
docker-compose up

# Start specific service
docker-compose up image-combiner
```

### Stop
```bash
# Stop containers
docker-compose stop

# Stop and remove containers
docker-compose down

# Stop, remove containers, and volumes
docker-compose down -v
```

### Logs
```bash
# View logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# View last 100 lines
docker-compose logs --tail=100
```

### Shell Access
```bash
# Access container shell
docker-compose exec image-combiner bash

# Or with docker directly
docker exec -it image-combiner bash
```

### Restart
```bash
# Restart the service
docker-compose restart

# Restart specific service
docker-compose restart image-combiner
```

## Resource Management

The `docker-compose.yml` includes resource limits:
- **CPU Limit:** 2 cores
- **Memory Limit:** 4GB
- **CPU Reservation:** 1 core
- **Memory Reservation:** 2GB

Adjust these in `docker-compose.yml` based on your system:

```yaml
deploy:
  resources:
    limits:
      cpus: '4'      # Increase for more processing power
      memory: 8G     # Increase for larger images
    reservations:
      cpus: '2'
      memory: 4G
```

## Troubleshooting

### Port Already in Use

If port 7860 is already in use, change it in `docker-compose.yml`:

```yaml
ports:
  - "8080:7860"  # Change 8080 to any available port
```

### Permission Issues

On Linux, if you encounter permission issues:

```bash
# Run with sudo
sudo docker-compose up -d

# Or add your user to docker group
sudo usermod -aG docker $USER
# Then logout and login again
```

### API Key Not Working

1. Verify your API key is correct in `.env`
2. Check the container logs:
   ```bash
   docker-compose logs -f
   ```
3. Ensure the API key has image generation permissions

### Container Keeps Restarting

Check logs for errors:
```bash
docker-compose logs --tail=50
```

Common issues:
- Missing or invalid API key
- Insufficient memory (increase in docker-compose.yml)
- Missing dependencies (rebuild with `--no-cache`)

### Out of Memory

Increase memory limits in `docker-compose.yml`:

```yaml
deploy:
  resources:
    limits:
      memory: 8G  # Increase this
```

Or run without limits (not recommended for production):

```yaml
# Comment out the deploy section
# deploy:
#   resources:
#     ...
```

## Production Deployment

For production deployment:

1. **Remove development volume mounts** in `docker-compose.yml`:
   ```yaml
   # Comment out these lines:
   # - ./app.py:/app/app.py
   # - ./image_combiner.py:/app/image_combiner.py
   ```

2. **Use environment file**:
   ```bash
   docker-compose --env-file .env.production up -d
   ```

3. **Enable HTTPS** (recommended):
   - Use a reverse proxy like Nginx or Traefik
   - Configure SSL certificates

4. **Set up monitoring**:
   ```bash
   # Check container health
   docker ps
   
   # Monitor resources
   docker stats image-combiner
   ```

## Cleaning Up

```bash
# Stop and remove everything
docker-compose down -v

# Remove images
docker rmi image-combiner:latest

# Prune unused Docker resources
docker system prune -a
```

## Updating the Application

```bash
# Pull latest code changes
git pull

# Rebuild and restart
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## Network Access

By default, the app is accessible on:
- **Local machine:** http://localhost:7860
- **Network (LAN):** http://YOUR_IP:7860

To find your IP:
```bash
# Windows
ipconfig

# Linux/Mac
ifconfig
# or
ip addr show
```

## Security Notes

- **Never commit `.env` file** with real API keys
- **Use `.env.example`** as a template
- **Restrict network access** in production environments
- **Keep Docker images updated** regularly
- **Use secrets management** for production deployments

## Support

For issues and questions:
1. Check the logs: `docker-compose logs -f`
2. Verify API key configuration
3. Ensure sufficient system resources
4. Check Docker and Docker Compose versions

## Version Information

- **Docker:** 20.10+ recommended
- **Docker Compose:** 1.29+ recommended
- **Python:** 3.11 (in container)
- **Gradio:** 4.0+ (in container)
