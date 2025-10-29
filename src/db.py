import pandas as pd

from sqlalchemy import create_engine, text
from sqlalchemy.engine.url import URL
from .config import db_url, db_url2, schema_to, schema, table_from
from dagster import get_dagster_logger

engine = create_engine(URL.create(**db_url))
engine2 = create_engine(URL.create(**db_url2))
logger = get_dagster_logger()

def fetch_data(query, chunksize=100000):
    with engine.connect() as connection:
        return pd.read_sql(query, connection, chunksize=chunksize)

def insert_data(data, table_name):
    try:
        data.to_sql(
            name=table_name,
            con=engine,
            schema=schema_to,
            if_exists='append',
            index=False
        )
    except Exception as e:
        print(f"Error occurred while inserting into table {table_name}: {e}")

def execute_query(query: str):
    try:
        with engine.begin() as conn:
            conn.execute(text(query))
        logger.info("Query executed successfully.")
    except Exception as e:
        logger.error(f"Error executing query: {e}")
        raise

def update_last_parsed_date(job_name: str, new_date: str):
    query = f"""
        UPDATE {schema_to}.last_parsed_state
           SET last_parsed_date = '{new_date}'
         WHERE job_name = '{job_name}';
    """
    execute_query(query)
    logger.info(f"Updated last_parsed_date for job '{job_name}' to {new_date}")
