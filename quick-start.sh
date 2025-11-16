#!/bin/bash

# LogiRisk AI Quick Start Script
# Sets up the development environment and starts all services

echo "🚀 LogiRisk AI Quick Start"
echo "=========================="

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your API keys before continuing."
    echo "   Required: OPENAI_API_KEY, WEATHER_API_KEY"
    read -p "Press Enter when you've updated the .env file..."
fi

# Create data directory
echo "📁 Creating data directory..."
mkdir -p data

# Build and start services
echo "🔨 Building Docker containers..."
docker-compose build

echo "🗄️  Starting PostgreSQL database..."
docker-compose up -d postgres

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

echo "🔧 Starting backend API..."
docker-compose up -d backend

echo "⚡ Generating mock data..."
docker-compose run --rm data-pipeline python mock-data/generate_shipments.py

echo "🎯 Starting all services..."
docker-compose up -d

echo ""
echo "✅ LogiRisk AI is now running!"
echo ""
echo "🌐 Access points:"
echo "   Frontend:  http://localhost:3000"
echo "   Backend:   http://localhost:5000"
echo "   Database:  localhost:5432"
echo ""
echo "📊 API Endpoints:"
echo "   GET  /api/shipments       - List all shipments"
echo "   GET  /api/shipments/stats - Shipment statistics"
echo "   POST /api/analyze-risk    - AI risk analysis"
echo ""
echo "🛑 To stop all services:"
echo "   docker-compose down"
echo ""
echo "📋 Check logs:"
echo "   docker-compose logs -f [service-name]"