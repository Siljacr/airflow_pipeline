from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime, timedelta
import sys
sys.path.insert(0, '/opt/airflow/scripts')
from fetch_and_store import fetch_and_store

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2025, 11, 28),
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

dag = DAG(
    'fetch_stocks',
    default_args=default_args,
    schedule_interval='*/5 * * * *',  # every 5 minutes
    catchup=False
)

task_fetch_store = PythonOperator(
    task_id='fetch_and_store_stock',
    python_callable=fetch_and_store,
    op_kwargs={'symbol': 'AAPL'},
    dag=dag
)
