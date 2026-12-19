from datetime import datetime

import requests
from airflow.sdk import PokeReturnValue, dag, task


@dag(start_date=datetime(2022, 12, 1), schedule="@daily", catchup=False)
def sensor_decorator():

    @task.sensor(poke_interval=30, timeout=3600, mode="poke")
    def check_dog_availability() -> PokeReturnValue:
        r = requests.get("https://dog.ceo/api/breeds/image/random")
        print(r.status_code)

        if r.status_code == 200:
            condition_met = True
            operator_return_value = r.json()["message"]
        else:
            condition_met = False
            operator_return_value = None
            print(f"Dog URL returned the status code {r.status_code}")

        return PokeReturnValue(is_done=condition_met, xcom_value=operator_return_value)

    # print the URL to the picture
    @task
    def print_dog_picture_url(url):
        print(url)

    print_dog_picture_url(check_dog_availability())


sensor_decorator()
