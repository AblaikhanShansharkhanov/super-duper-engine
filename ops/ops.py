import logging
import sys
import gc
import warnings

import pandas as pd
from datetime import datetime, timedelta
from src.db import fetch_data, insert_data
from src.parse import parse_file
from src.config import schema, table_from, file_configs
from dagster import op, get_dagster_logger


warnings.simplefilter(action='ignore', category=FutureWarning)
warnings.simplefilter(action='ignore', category=DeprecationWarning)
pd.options.mode.chained_assignment = None

# Configure logging
logging.basicConfig(stream=sys.stdout, level=logging.INFO)
logger = get_dagster_logger()


@op
def qpragma_parsing(start_date_str, end_date_str):
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
    logger.info(f"Start date: {start_date}")
    logger.info(f"End date: {end_date}")
    current_date = start_date

    while current_date <= end_date:
        date_str = current_date.strftime("%Y-%m-%d")
        logger.info(f"---> Processing date: {date_str}")
        for file_type, config in file_configs.items():
            table_to = config['table']
            query = f"""
                SELECT *
                FROM {schema}.{table_from}
                WHERE modif_date = '{date_str}' and file_name ='{file_type}'
                ORDER BY modif_date, modif_time
            """
            try:
                data_chunks = fetch_data(query)
                chunk_index = 0
                for chunk in data_chunks:
                    chunk_index += 1
                    if not chunk.empty:
                        parsed_data = parse_file(chunk, file_type)
                        insert_data(parsed_data, table_to)
                        logger.info(f"Data for {file_type} on {date_str} parsed and inserted successfully, chunk {chunk_index}")
                    else:
                        logger.info(f"No data found for {file_type} on {date_str}")
            except Exception as e:
                logger.error(f"Error processing data for {file_type} on {date_str}: {e}")
            finally:
                gc.collect()
        current_date += timedelta(days=1)

    logger.info(f"---> Parsing complited.")

