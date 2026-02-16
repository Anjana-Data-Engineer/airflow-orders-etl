# orders_dag.py
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator

from orders_etl_logic import extract, transform, load  # import your ETL functions


def extract_task_callable(**context):
    df = extract()
    # push DataFrame to XCom as JSON string (simplest for now: just re-run in each task)
    context["ti"].xcom_push(key="orders_rows", value=len(df))
    return True


def transform_task_callable(**context):
    df = extract()
    df = transform(df)
    context["ti"].xcom_push(key="orders_clean_rows", value=len(df))
    return True


def load_task_callable(**context):
    df = extract()
    df = transform(df)
    load(df)
    return True


with DAG(
    dag_id="orders_etl_logic",
    start_date=datetime(2026, 2, 15),
    schedule_interval="@daily",
    catchup=False,
    default_args={
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["etl", "orders"],
) as dag:

    extract_task = PythonOperator(
        task_id="extract_orders",
        python_callable=extract_task_callable,
    )

    transform_task = PythonOperator(
        task_id="transform_orders",
        python_callable=transform_task_callable,
    )

    load_task = PythonOperator(
        task_id="load_orders",
        python_callable=load_task_callable,
    )

    extract_task >> transform_task >> load_task
