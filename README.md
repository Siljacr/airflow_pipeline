# Dockerized Airflow Stock Pipeline

## Overview
Fetches stock market data hourly using Alpha Vantage API and stores in PostgreSQL using Airflow.

## Steps to Run
1. Open terminal in project root.
2. Run:
docker compose down
docker compose up --build

3. Wait 2–3 minutes for Airflow to initialize.
4. Open Airflow Web UI: http://localhost:8081
   - Username: admin
   - Password: admin
5. Enable DAG: **fetch_stocks_dag**

## Technologies
- Docker, Docker Compose
- Apache Airflow
- Python (requests, psycopg2)
- PostgreSQL
