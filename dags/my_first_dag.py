"""Daily BashOperator ETL demo based on the tutorial lab."""

from datetime import datetime, timedelta
from pathlib import Path

from airflow import DAG
from airflow.operators.bash import BashOperator

DATA_DIR = Path("/opt/airflow/data")

DEFAULT_ARGS = {
    "owner": "airflow",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="my-first-dag",
    default_args=DEFAULT_ARGS,
    description="Extract, transform, and load Linux user data with BashOperator",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["bash", "etl", "portfolio"],
) as dag:
    extract = BashOperator(
        task_id="extract",
        bash_command=(
            f'mkdir -p "{DATA_DIR}" && '
            f'cut -d":" -f1,3,6 /etc/passwd > "{DATA_DIR / "extracted-data.txt"}"'
        ),
    )

    transform_and_load = BashOperator(
        task_id="transform_and_load",
        bash_command=(
            f'tr ":" "," < "{DATA_DIR / "extracted-data.txt"}" '
            f'> "{DATA_DIR / "transformed-data.csv"}"'
        ),
    )

    extract >> transform_and_load
