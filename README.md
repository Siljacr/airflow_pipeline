# Airflow Stock Fetcher Pipeline

## Project Overview
This project is a **stock fetching pipeline** using Apache Airflow.  
It fetches stock prices every 5 minutes and stores them in a PostgreSQL database.

## Folder Structure
airflow_pipeline/
├── docker-compose.yml
├── .env
├── db/
│ └── init.sql
├── airflow/
│ ├── Dockerfile
│ ├── requirements.txt
│ ├── dags/
│ │ └── fetch_stocks_dag.py
│ └── scripts/
│ └── fetch_and_store.py

## Setup & Run

### 1. Clone the repo
```bash
git clone <your-github-repo-link>
cd airflow_pipeline

### 2. Start Docker containers
docker compose up --build -d

### 3. Create Airflow Admin User
docker exec -it airflow airflow users create \
    --username admin \
    --password admin \
    --firstname Admin \
    --lastname User \
    --role Admin \
    --email admin@example.com

### 4. Access Airflow UI
Open http://localhost:8080
 in your browser.
Login with:
Username: admin
Password: admin

### 5. Run DAG
Go to the fetch_stocks DAG in Airflow UI.
Trigger it manually or wait for the schedule (*/5 * * * *).

Notes

Using SequentialExecutor locally is fine for testing.

PostgreSQL database is initialized via db/init.sql.

All Python packages are listed in airflow/requirements.txt.


---

## **4️⃣ GitHub Upload Commands**

Assuming you are in `C:\Users\Silja CR\Desktop\airflow_pipeline`:

```powershell
# Initialize git (if not already)
git init

# Add remote (replace <url> with your GitHub repo URL)
git remote add origin <your-github-repo-url>

# Add files
git add .

# Commit
git commit -m "Initial commit - Airflow stock pipeline project"

# Push to main branch
git branch -M main
git push -u origin main
