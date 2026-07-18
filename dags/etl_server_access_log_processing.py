"""Practice DAG: download, extract, transform, and compress a server access log."""

from datetime import datetime, timedelta
from pathlib import Path

from airflow import DAG
from airflow.operators.bash import BashOperator

DATA_DIR = Path("/opt/airflow/data")
SOURCE_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBM-DB0250EN-SkillsNetwork/labs/Apache%20Airflow/"
    "Build%20a%20DAG%20using%20Airflow/web-server-access-log.txt"
)

DEFAULT_ARGS = {
    "owner": "airflow",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="ETL_Server_Access_Log_Processing",
    default_args=DEFAULT_ARGS,
    description="Process a server access log with a BashOperator ETL pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["bash", "etl", "practice"],
) as dag:
    download = BashOperator(
        task_id="download",
        bash_command=(
            f'mkdir -p "{DATA_DIR}" && '
            f'curl --fail --location --retry 3 "{SOURCE_URL}" '
            f'--output "{DATA_DIR / "web-server-access-log.txt"}"'
        ),
    )

    extract = BashOperator(
        task_id="extract",
        bash_command=(
            f'cut -d"#" -f1,4 "{DATA_DIR / "web-server-access-log.txt"}" '
            f'> "{DATA_DIR / "extracted-data.txt"}"'
        ),
    )

    transform = BashOperator(
        task_id="transform",
        bash_command=(
            f'tr "[:lower:]" "[:upper:]" < "{DATA_DIR / "extracted-data.txt"}" '
            f'> "{DATA_DIR / "transformed-data.txt"}"'
        ),
    )

    load = BashOperator(
        task_id="load",
        bash_command=(
            f'gzip -c "{DATA_DIR / "transformed-data.txt"}" '
            f'> "{DATA_DIR / "transformed-data.txt.gz"}"'
        ),
    )

    download >> extract >> transform >> load
