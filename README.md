![Python](https://img.shields.io/badge/python-3.11-blue)
![Docker](https://img.shields.io/badge/docker-ready-blue)

# Crypto ETL Pipeline

A modular ETL system that extracts cryptocurrency market data from the CoinGecko API, applies schema validation and transformations, and stores historical data with incremental updates.

The project supports:

- CLI execution
- FastAPI service
- Scheduled background jobs
- Dockerized deployment

---

## Architecture Overview

The system follows a modular ETL architecture with clear separation of concerns.

### Extraction Layer — `api_client.py`

- Handles HTTP requests  
- Implements retry strategy  
- Validates API response structure  
- Uses configuration-driven parameters  

### Transformation Layer — `processor.py`

- Selects required columns  
- Enforces schema validation  
- Converts data types  
- Handles missing and invalid values  
- Applies normalization rules  

### Load Layer — `storage.py`

- Ensures directory creation  
- Supports CSV and Parquet formats  
- Appends incremental historical data  
- Removes duplicates based on (`id`, `last_updated`)  

### Orchestration Layer — `pipeline.py`

- Loads configuration (`config.yaml`)  
- Performs fail-fast validation  
- Coordinates ETL flow  
- Implements structured logging  

### Interfaces

- CLI interface (`cli.py`)  
- FastAPI service (with scheduler support)  
- Docker container deployment  

---

## Configuration

The system is fully configuration-driven via `config.yaml`.

Example:

```yaml
api:
  base_url: "https://api.coingecko.com/api/v3"
  endpoint: "/coins/markets"
  vs_currency: "usd"
  per_page: 10
  retries: 3
  timeout: 8

storage:
  output_dir: "data/raw"
  filename_prefix: "crypto_data"
  format: "csv"

logging:
  level: "INFO"
```

## Running Locally

### CLI Mode
`python cli.py --config config.yaml`

### API Mode
`uvicorn api.app:app --reload`

## Available Endpoints

GET /health

GET /history

Scheduler control endpoints (if enabled)

## Docker Deployment

### Build Image
`docker build -t crypto-etl .`

### Run Container
`docker run -p 8000:8000 crypto-etl`

## Design Principles

Separation of concerns

Configuration-driven architecture

Fail-fast validation

Incremental historical storage

Resilient HTTP requests

Containerized deployment

## Future Improvements

Replace CSV with PostgreSQL

Add monitoring & metrics

Implement Pydantic schema validation

Add automated tests