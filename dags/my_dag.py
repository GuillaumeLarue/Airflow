from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator
from airflow.sdk import dag


def _say_hello():
    print("hello from task_a")


@dag(schedule=None)
def my_dag():
    task_a = PythonOperator(
        task_id="task_a",
        python_callable=_say_hello,
    )

    task_b = BashOperator(
        task_id="task_b",
        bash_command="echo 'hello from task_b'",
    )

    task_c = BashOperator(
        task_id="task_c",
        bash_command="echo 'pipeline done!'",
    )

    task_a >> task_b >> task_c


my_dag()
