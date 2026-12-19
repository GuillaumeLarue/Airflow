from datetime import datetime

from airflow.sdk import dag, task


@dag(start_date=datetime(2025, 1, 1), schedule=None, catchup=False)
def cli():

    @task
    def my_task(val):
        # raise AirflowException()
        print(val)
        return 42

    my_task(80)


cli()
