@echo off
echo 🚀 LogiRisk AI Quick Start
echo ==========================

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not running. Please start Docker and try again.
    pause
    exit /b 1
)

REM Create .env file if it doesn't exist
if not exist .env (
    echo 📝 Creating .env file from template...
    copy .env.example .env
    echo ⚠️  Please edit .env file with your API keys before continuing.
    echo    Required: OPENAI_API_KEY, WEATHER_API_KEY
    pause
)

REM Create data directory
echo 📁 Creating data directory...
if not exist data mkdir data

REM Build and start services
echo 🔨 Building Docker containers...
docker-compose build

echo 🗄️  Starting PostgreSQL database...
docker-compose up -d postgres

REM Wait for database to be ready
echo ⏳ Waiting for database to be ready...
timeout /t 10 /nobreak >nul

echo 🔧 Starting backend API...
docker-compose up -d backend

echo ⚡ Generating mock data...
docker-compose run --rm data-pipeline python mock-data/generate_shipments.py

echo 🎯 Starting all services...
docker-compose up -d

echo.
echo ✅ LogiRisk AI is now running!
echo.
echo 🌐 Access points:
echo    Frontend:  http://localhost:3000
echo    Backend:   http://localhost:5000
echo    Database:  localhost:5432
echo.
echo 📊 API Endpoints:
echo    GET  /api/shipments       - List all shipments
echo    GET  /api/shipments/stats - Shipment statistics
echo    POST /api/analyze-risk    - AI risk analysis
echo.
echo 🛑 To stop all services:
echo    docker-compose down
echo.
echo 📋 Check logs:
echo    docker-compose logs -f [service-name]

pause