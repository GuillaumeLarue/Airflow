FROM apache/airflow:3.4.0-python3.14

COPY pyproject.toml uv.lock /tmp/project/
RUN uv export --frozen --no-dev --no-emit-project --project /tmp/project -o /tmp/requirements.txt \
 && pip install --no-cache-dir -r /tmp/requirements.txt