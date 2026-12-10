from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

#defining tasks
def preprocess_data():
    print("Preprecossing data...")

def train_model():
    print("Training Model")

def evaluate_model():
    print("Evaluate Models")


#define tag
with DAG (
    "ml_pipeline",
    start_date = (2026,1,1),
    schedule_interval = '@weekly'
) as dag:
    