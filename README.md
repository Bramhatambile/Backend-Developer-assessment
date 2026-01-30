# Customer Data Pipeline

A microservices-based data pipeline system that demonstrates ETL operations with Flask, FastAPI, and PostgreSQL.

## Architecture

- **Mock Server** (Flask): Serves customer data from JSON files on port 5000
- **Pipeline Service** (FastAPI): Ingests data from mock server and stores in PostgreSQL on port 8000  
- **Database** (PostgreSQL): Persistent storage for customer data on port 5432

## Prerequisites

- Docker Desktop (running)
- Python 3.10+
- Git

Verify Docker is working:
```bash
docker --version
docker-compose --version
```

## Quick Start

1. Clone the repository
2. Start all services:
```bash
docker-compose up -d --build
```

3. Test the services:
```bash
# Test Flask mock server
curl http://localhost:5000/api/health
curl http://localhost:5000/api/customers?page=1&limit=5

# Ingest data into pipeline
curl -X POST http://localhost:8000/api/ingest

# Get customers from pipeline service
curl http://localhost:8000/api/customers?page=1&limit=5
```

## API Endpoints

### Mock Server (Flask - Port 5000)
- `GET /api/health` - Health check
- `GET /api/customers` - Get paginated customers (supports `page` and `limit` params)
- `GET /api/customers/{id}` - Get single customer by ID

### Pipeline Service (FastAPI - Port 8000)
- `POST /api/ingest` - Ingest all customer data from mock server
- `GET /api/customers` - Get paginated customers from database (supports `page` and `limit` params)
- `GET /api/customers/{id}` - Get single customer by ID from database

## Project Structure

```
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── database.py
    ├── Dockerfile
    └── requirements.txt
```

## Database Schema

The `customers` table contains:
- `customer_id` VARCHAR(50) PRIMARY KEY
- `first_name` VARCHAR(100) NOT NULL
- `last_name` VARCHAR(100) NOT NULL
- `email` VARCHAR(255) NOT NULL
- `phone` VARCHAR(20)
- `address` TEXT
- `date_of_birth` DATE
- `account_balance` DECIMAL(15,2)
- `created_at` TIMESTAMP

## Development

### View logs
```bash
docker-compose logs -f [service-name]
```

### Stop services
```bash
docker-compose down
```

### Connect to database
```bash
docker-compose exec postgres psql -U postgres -d customer_db
```

## Features

- Paginated API responses
- Upsert operations (handles duplicate customer IDs)
- Containerized microservices
- Health check endpoints
- Error handling with proper HTTP status codes
- Environment-based configuration