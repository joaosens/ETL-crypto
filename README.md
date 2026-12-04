# Crypto ETL Pipeline

## Overview
A modular, configuration‑driven ETL system that extracts cryptocurrency market data from the CoinGecko API, validates and transforms the payload, and stores incremental historical snapshots in CSV or Parquet. The pipeline can be run via CLI, FastAPI endpoint, or scheduled background jobs.

## Tech Stack
- Python 3.11
- FastAPI
- APScheduler
- Pandas
- PyYAML
- Requests with retry logic
- Docker

## Architecture & Features
- **Extraction (`api_client.py`)**: HTTP client with configurable retries, timeout, and query parameters.
- **Transformation (`processor.py`)**: Schema enforcement, column selection, type casting, UTC datetime conversion, and null checks.
- **Load (`storage.py`)**: Automatic directory creation, format‑agnostic persistence, incremental appends, duplicate removal on `id`+`last_updated`.
- **Orchestration (`pipeline.py`)**: Config validation (`fail_fast`), structured logging, and end‑to‑end coordination.
- **Interfaces**:
  - CLI (`cli.py`) – `python -m src.cli --config configs/config.yaml`
  - FastAPI (`api/app.py`) – health and history endpoints, scheduler runs every 10 min.
  - Docker – reproducible container with entrypoint `uvicorn api.app:app`.

## Quick Setup
```bash
git clone <repo-url>
cd ETL-crypto
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.cli --config configs/config.yaml   # one‑off run
# Or start API
uvicorn api.app:app --host 0.0.0.0 --port 8000
```

## Running with Docker
```bash
docker build -t crypto-etl .
docker run -d -p 8000:8000 crypto-etl
```