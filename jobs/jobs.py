from dagster import job
from assets.assets import parsing

@job(name="qpragma_parser")
def parsing_job():
    parsing()