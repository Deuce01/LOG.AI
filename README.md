# LogiRisk AI: Real-Time Supply Chain Risk Monitor

## Overview
LogiRisk AI is a cloud-native, AI-enhanced platform designed to provide real-time supply chain risk analysis for Small and Medium-sized Enterprises (SMEs). The platform ingests, processes, and visualizes global logistics data, offering users a simple risk dashboard and actionable, AI-driven insights.

## Architecture
- **Data Pipeline**: PySpark jobs for processing 1M+ shipment records daily
- **Backend API**: Flask REST API serving shipment data and AI analysis
- **Frontend**: React dashboard with map visualization
- **Database**: PostgreSQL for shipment and risk data
- **AI Integration**: LLM API for risk analysis and recommendations
- **Deployment**: Oracle Cloud Infrastructure (OCI)

## Project Structure
```
LOG.AI/
├── backend/           # Flask API server
├── frontend/          # React dashboard
├── data-pipeline/     # PySpark data processing
├── docker-compose/    # Container orchestration
├── config/           # Configuration files
├── docs/             # Documentation
└── tests/            # Test suites
```

## Quick Start
1. Clone the repository
2. Set up environment variables (see config/README.md)
3. Run `docker-compose up` to start all services
4. Access the dashboard at http://localhost:3000

## Development Phases
- **Epic 1**: Data Ingestion & Risk Scoring
- **Epic 2**: Full-Stack Dashboard
- **Epic 3**: AI Risk Analyst

## Tech Stack
- **Data Processing**: PySpark, Python
- **Backend**: Flask, PostgreSQL
- **Frontend**: React, Leaflet Maps
- **AI**: OpenAI/Anthropic API
- **Infrastructure**: Docker, Oracle Cloud