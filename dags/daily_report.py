from airflow.sdk import dag
from airflow.providers.standard.operators.bash import BashOperator


@dag(schedule=None, tags=["lab", "bonus"], doc_md=__doc__)
def daily_report():
    collect = BashOperator(
        task_id="collect",
        bash_command="echo 'Collecting yesterday numbers...'",
    )

    publish = BashOperator(
        task_id="publish",
        bash_command="echo 'Report published!'",
    )

    collect >> publish


daily_report()
