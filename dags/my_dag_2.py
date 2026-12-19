from datetime import datetime

from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk import chain, dag

default_args = {
    "retries": 3,
}


@dag(
    "my_dag",
    start_date=datetime(2025, 1, 1),
    default_args=default_args,
    description="A simple tutorial DAG",
    tags=["data_science"],
    schedule="@daily",
)
def my_dag():
    task_a = PythonOperator(task_id="task_a", python_callable=lambda: print("a"))
    task_b = PythonOperator(task_id="task_b", python_callable=lambda: print("b"))
    task_c = PythonOperator(task_id="task_c", python_callable=lambda: print("c"))
    task_d = PythonOperator(task_id="task_d", python_callable=lambda: print("d"))
    task_e = PythonOperator(task_id="task_e", python_callable=lambda: print("e"))

    chain(task_a, [task_b, task_c], [task_d, task_e])
