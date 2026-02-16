# etl_logic.py
import pandas as pd
from sqlalchemy import create_engine

ORDERS_DATA = "/opt/airflow/dags/H+ Sport orders.xlsx"
SHEET_NAME = "data"
DB_URL = "postgresql://airflow:airflow@postgres:5432/airflow"


def extract():
    """Read Excel into a DataFrame."""
    df = pd.read_excel(ORDERS_DATA, sheet_name=SHEET_NAME)
    return df


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Clean columns."""
    drop_cols = [c for c in ["CustomersComment", "SalespersonsComment"] if c in df.columns]
    df = df.drop(columns=drop_cols)
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]
    return df


def load(df: pd.DataFrame):
    """Write DataFrame to PostgreSQL."""
    engine = create_engine(DB_URL)
    df.to_sql("orders", engine, if_exists="replace", index=False)
    print("Loaded orders table!")
