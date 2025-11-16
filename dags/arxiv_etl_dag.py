import os
from datetime import datetime
from airflow.decorators import dag, task
from scripts.extract import extract_contents
from scripts.transform import clean_arxiv_data

ARXIV_RECENT_CS_URL = "https://arxiv.org/list/cs/recent"
CONTAINER_ROOT_DIR = "/opt/airflow/data"
RAW_DATA_DIR = os.path.join(CONTAINER_ROOT_DIR, "raw")
STAGING_DATA_DIR = os.path.join(CONTAINER_ROOT_DIR, "staging")

@dag(
    dag_id = "arxiv_etl_dag",
    description = "ETL pipeline for arxiv data (extract -> transform)",
    schedule = "@once",
    start_date= datetime(2025, 11, 1),
    catchup = False,
)

def arxiv_etl():
    
    @task
    def extract_task(url:str, path:str):
        data = extract_contents(url, path)

        return data
    
    @task
    def transform_task(raw_data,path):
        clean_arxiv_data(raw_data,path)

    transform_task(extract_task(ARXIV_RECENT_CS_URL, RAW_DATA_DIR), STAGING_DATA_DIR)

dag = arxiv_etl()