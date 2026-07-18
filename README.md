# Apache Airflow DAG with BashOperator

A compact Apache Airflow portfolio project that demonstrates how to build and run daily ETL workflows with `BashOperator`.

## What It Demonstrates

- Defining Airflow DAGs and task dependencies
- Scheduling daily workflows
- Running shell-based extract, transform, and load tasks
- Validating DAGs through the Airflow CLI and Web UI
- Packaging Airflow locally with Docker Compose

## Workflows

### `my-first-dag`

1. Extracts username, user ID, and home directory fields from `/etc/passwd`
2. Converts the colon-delimited output to CSV

### `ETL_Server_Access_Log_Processing`

1. Downloads a server access log
2. Extracts the timestamp and visitor ID
3. Converts the extracted values to uppercase
4. Compresses the transformed file with gzip

## Project Structure

```text
apache-airflow-create-DAG-BashOperator-demo/
├── dags/
│   ├── my_first_dag.py
│   └── etl_server_access_log_processing.py
├── data/                  # Runtime output; generated files are ignored
├── tests/
│   └── test_project.py
├── .dockerignore
├── .gitignore
├── docker-compose.yml
├── LICENSE
└── README.md
```

## Run Locally

### Requirements

- Docker Desktop
- Docker Compose v2

### Start Airflow

```bash
docker compose up -d
```

Open `http://localhost:8080` and sign in with:

```text
Username: airflow
Password: airflow
```

Enable a DAG, then trigger it from the Airflow Web UI.

### Verify with the CLI

```bash
docker compose exec airflow airflow dags list
docker compose exec airflow airflow tasks list my-first-dag
docker compose exec airflow airflow tasks list ETL_Server_Access_Log_Processing
```

### Stop the Project

```bash
docker compose down
```

Generated task outputs appear in `data/` and are excluded from Git.

## Learning Objective

This project preserves the tutorial's core objective: using Apache Airflow and `BashOperator` to create, schedule, submit, and run shell-based ETL pipelines.
