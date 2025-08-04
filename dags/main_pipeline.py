# dags/main_pipeline.py

from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'giobbva',
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='etl_mynta_csv_to_mongodb',
    default_args=default_args,
    description='Limpia CSV y lo carga a MongoDB',
    schedule_interval=None,
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['etl', 'mongo', 'informacion'],
) as dag:

    run_etl_and_load = BashOperator(
        task_id='clean_and_load_csv_to_mongo',
        bash_command='python /opt/airflow/src/etl_script.py',
    )

    run_etl_and_load
