# Airflow


Ressources : 
- Airflow registry : https://airflow.apache.org/registry/providers/
- Airflow local : http://localhost:8080/dags
- Cours utilisé : https://academy.astronomer.io/path/airflow-101

Add Airflow lib :

```bash
uv add apache-airflow-providers-databricks
uv sync

docker compose up -d --build
```