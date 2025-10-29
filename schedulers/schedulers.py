from datetime import timedelta, datetime
from dagster import schedule, DefaultScheduleStatus
from jobs.jobs import parsing_job
from src.config import schema_to, schema, table_from
from src.db import fetch_data
from dagster import op, get_dagster_logger
# Configure logging
logger = get_dagster_logger()

PARSING_CRON = "0 8 * * 1-5"

@schedule(
    name="parsing_schedule",
    cron_schedule=PARSING_CRON,
    job=parsing_job,
    execution_timezone="Asia/Almaty",
    default_status=DefaultScheduleStatus.STOPPED,
)

def parsing_schedule(_context):
    try:
        query_last_parsed_date = f"""
            SELECT MAX(last_parsed_date) AS max_last_parsed_date
            FROM {schema_to}.last_parsed_state
        """
        df_last_parsed_date = fetch_data(query_last_parsed_date, chunksize=None)
        last_parsed_date = df_last_parsed_date["max_last_parsed_date"].iloc[0]

        if not last_parsed_date:
            logger.warning("No last_parsed_date found. Skipping schedule run.")
            return {}

        # 2) Fetch max_modif_date for rows >= last_parsed_date
        query_max_modif_date = f"""
            SELECT MAX(modif_date) AS max_modif_date
            FROM {schema}.{table_from}
            WHERE modif_date >= '{last_parsed_date}'
        """
        df_max_modif_date = fetch_data(query_max_modif_date, chunksize=None)
        max_modif_date = df_max_modif_date["max_modif_date"].iloc[0]

        if not max_modif_date:
            logger.warning(
                f"No new modif_date found in '{schema}.{table_from}' "
                f"for dates >= {last_parsed_date}. Skipping schedule run."
            )
            return {}

        start_dt = datetime.strptime(last_parsed_date, "%Y-%m-%d") + timedelta(days=1)
        end_dt = datetime.strptime(max_modif_date, "%Y-%m-%d")

        if start_dt > end_dt:
            logger.info(
                f"No new days to parse (start_dt={start_dt.strftime('%Y-%m-%d')} > end_dt={end_dt.strftime('%Y-%m-%d')})."
            )
            return {}

        start_date_str = start_dt.strftime("%Y-%m-%d")
        end_date_str = end_dt.strftime("%Y-%m-%d")

        logger.info(
            f"Scheduling run from {start_date_str} to {end_date_str}."
        )

        return {
            "ops": {
                "qpragma_parsing": {
                    "config": {
                        "start_date_str": start_date_str,
                        "end_date_str": end_date_str,
                    }
                }
            }
        }

    except Exception as e:
        logger.error(
            f"Error in schedule logic: {e}. Skipping schedule run."
        )
        return {}