import logging
import sys
from datetime import datetime, timedelta

from dagster import asset, get_dagster_logger, Field, String
from ops.ops import qpragma_parsing
from src.db import update_last_parsed_date

# Configure logging
logging.basicConfig(stream=sys.stdout, level=logging.INFO)
logger = get_dagster_logger()

@asset(
    name="qpragma_parsing",
    config_schema={
        "start_date_str": Field(String, is_required=True, description="Start date in YYYY-MM-DD format"),
        "end_date_str": Field(String, is_required=True, description="End date in YYYY-MM-DD format")
    }
)
def parsing(context) -> None:
    logger.info(f"Parsing...")
    start_date_str = context.op_config.get("start_date_str")
    end_date_str = context.op_config.get("end_date_str")
    try:
        qpragma_parsing(start_date_str, end_date_str)
        update_last_parsed_date("qpragma_parsing", end_date_str)
    except Exception as e:
        logger.error("Parsing failed, not updating last_parsed_date")
        raise
