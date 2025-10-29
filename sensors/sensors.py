from dagster import sensor, RunRequest, SkipReason, define_asset_job, get_dagster_logger
from sqlalchemy import create_engine, text
from sqlalchemy.engine.url import URL
from datetime import datetime, timedelta
from src.config import db_url, db_url2, schema_to, schema, table_from
from jobs.jobs import parsing_job

# Настроим логирование
logger = get_dagster_logger()

@sensor(name='wait_history_parsing', job=parsing_job, minimum_interval_seconds=600)
def parsing_sensor(context):
    engine = create_engine(URL.create(**db_url))  # Подключение к базе данных
    engine2 = create_engine(URL.create(**db_url2))

    try:
        # Проверка наличия новых записей в orders.orders
        query_check_orders = text(f"""
            SELECT COUNT(*) 
            FROM orders.orders 
            WHERE target_table = '{schema}.{table_from}'
            AND to_char(start_date, 'YYYY-MM-DD') = to_char(current_date, 'YYYY-MM-DD')
            AND status = 3;
        """)

        with engine2.connect() as connection:
            result = connection.execute(query_check_orders).scalar()

        if result == 0:
            logger.info("No new records found in orders.orders. Skipping sensor execution.")
            return SkipReason("No new records to process.")

        logger.info(f"Found {result} new records in orders.orders. Proceeding with further checks...")

        logger.info(f"Selecting last parsed date from {schema_to}.last_parsed_state ...")
        # Получаем дату последнего парсинга
        query_last_parsed_date = text(f"""
            SELECT MAX(last_parsed_date) AS max_last_parsed_date
            FROM {schema_to}.last_parsed_state
            WHERE job_name = 'qpragma_parsing'
        """)

        with engine.connect() as connection:
            last_parsed_date = connection.execute(query_last_parsed_date).scalar()

        if not last_parsed_date:
            logger.warning("No last_parsed_date found. Skipping sensor execution.")
            return SkipReason("No last_parsed_date in last_parsed_state.")

        logger.info(f"Last parsed date: {last_parsed_date}")

        logger.info(f"Selecting max modif date from {schema}.{table_from} ...")
        # Получаем максимальную дату модификации данных
        query_max_modif_date = text(f"""
            SELECT MAX(modif_date) AS max_modif_date
            FROM {schema}.{table_from}
            WHERE modif_date >= :last_parsed_date
        """)

        with engine.connect() as connection:
            max_modif_date = connection.execute(query_max_modif_date, {"last_parsed_date": last_parsed_date}).scalar()

        if not max_modif_date:
            logger.warning(f"No new modif_date found in '{schema}.{table_from}' after {last_parsed_date}.")
            return SkipReason("No new records to process.")

        logger.info(f"Max modif date: {max_modif_date}")

        # Определяем start_date и end_date
        start_dt = datetime.strptime(str(last_parsed_date), "%Y-%m-%d") + timedelta(days=1)
        end_dt = datetime.strptime(str(max_modif_date), "%Y-%m-%d")

        if start_dt > end_dt:
            logger.info(f"No new days to process (start_dt={start_dt.strftime('%Y-%m-%d')} > end_dt={end_dt.strftime('%Y-%m-%d')}).")
            return SkipReason("No new days to process.")

        start_date_str = start_dt.strftime("%Y-%m-%d")
        end_date_str = end_dt.strftime("%Y-%m-%d")

        logger.info(f"Triggering job with date range: {start_date_str} - {end_date_str}.")

        return RunRequest(
            run_key=None,
            run_config={
                "ops": {
                    "qpragma_parsing": {
                        "config": {
                            "start_date_str": start_date_str,
                            "end_date_str": end_date_str,
                        }
                    }
                }
            }
        )

    except Exception as e:
        logger.error(f"Error in sensor logic: {e}")
        return SkipReason(f"Error occurred while checking data. Reason: {e}")
