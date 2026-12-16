import datetime

from airflow.sdk import dag
from airflow.providers.standard.operators.empty import EmptyOperator


@dag(start_date=datetime.datetime(2026, 12, 1), schedule="@daily", description="toto")
def generate_dag():
    EmptyOperator(task_id="task")


generate_dag()

