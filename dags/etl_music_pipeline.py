from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

# Agregar ruta scripts dentro del contenedor Airflow
sys.path.append("/opt/airflow/scripts")

# Imports correctos
from extract import extract_spotify, extract_grammys
from clean import clean_data
from transform import transform_merge
from load import load_csv, load_dw

default_args = {
    "owner": "erlang",
    "start_date": datetime(2024, 1, 1),
}

with DAG(
    dag_id="etl_music_pipeline",
    schedule_interval=None,
    catchup=False,
    default_args=default_args,
    tags=["etl", "music"],
) as dag:

    extract_spotify_task = PythonOperator(
        task_id="extract_spotify",
        python_callable=extract_spotify,
    )

    extract_grammys_task = PythonOperator(
        task_id="extract_grammys",
        python_callable=extract_grammys,
    )

    clean_task = PythonOperator(
        task_id="clean_data",
        python_callable=clean_data,
    )

    transform_task = PythonOperator(
        task_id="transform_merge",
        python_callable=transform_merge,
    )

    load_csv_task = PythonOperator(
        task_id="load_csv",
        python_callable=load_csv,
    )

    load_dw_task = PythonOperator(
        task_id="load_dw",
        python_callable=load_dw,
    )

    # Pipeline ETL
    [extract_spotify_task, extract_grammys_task] >> clean_task >> transform_task >> [load_csv_task, load_dw_task]