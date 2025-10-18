@echo off
REM Image Combiner - Docker Quick Start Script for Windows

echo =========================================
echo Image Combiner - Docker Setup
echo =========================================
echo.

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not running. Please start Docker Desktop first.
    pause
    exit /b 1
)

echo ✅ Docker is running
echo.

REM Check if .env file exists
if not exist .env (
    echo 📝 Creating .env file from template...
    copy .env.example .env
    echo ⚠️  Please edit .env file and add your Gemini API key!
    echo.
    pause
)

REM Build and start
echo 🔨 Building Docker image...
docker-compose build

echo.
echo 🚀 Starting Image Combiner...
docker-compose up -d

echo.
echo ✅ Image Combiner is now running!
echo.
echo 📱 Access the application at: http://localhost:7860
echo.
echo Useful commands:
echo   View logs:     docker-compose logs -f
echo   Stop app:      docker-compose down
echo   Restart app:   docker-compose restart
echo.
echo =========================================
pause
