import os

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import dag
from airflow.sdk.definitions.decorators import task


@dag(
    'check_dag',
    default_args={"retries": 2},
    schedule="@daily",
)
def check_dag():

    create_file = BashOperator(task_id='task1', bash_command='echo "toto" >> /tmp/toto')
    read_file = BashOperator(task_id='task2', bash_command='cat /tmp/toto')
    remove_file = BashOperator(task_id='task3', bash_command='rm /tmp/toto')

    create_file >> read_file >> remove_file


check_dag()