"""Lightweight repository checks that do not require Airflow to be installed."""

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAGS_DIR = ROOT / "dags"


def test_dag_files_are_valid_python() -> None:
    for path in DAGS_DIR.glob("*.py"):
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def test_expected_dag_ids_exist() -> None:
    combined = "\n".join(path.read_text(encoding="utf-8") for path in DAGS_DIR.glob("*.py"))
    assert 'dag_id="my-first-dag"' in combined
    assert 'dag_id="ETL_Server_Access_Log_Processing"' in combined


def test_core_bashoperator_workflow_is_preserved() -> None:
    first_dag = (DAGS_DIR / "my_first_dag.py").read_text(encoding="utf-8")
    assert "BashOperator" in first_dag
    assert "cut -d" in first_dag
    assert "tr" in first_dag
    assert "extract >> transform_and_load" in first_dag
