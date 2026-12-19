import pendulum
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.databricks.operators.databricks import (
    DatabricksCreateJobsOperator,
)

with DAG(
    dag_id="hello-world-dag",
    start_date=pendulum.datetime(2026, 12, 1),
    schedule="@daily",
    default_args={"retries": 2},
    tags=["test"],
    max_consecutive_failed_dag_runs=2,
):
    op = BashOperator(task_id="hello_world", bash_command="echo Hello World!")
    print(op.retries)
