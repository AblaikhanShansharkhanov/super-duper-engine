from dagster import Definitions
from jobs.jobs import parsing_job
from schedulers.schedulers import parsing_schedule
from assets.assets import parsing
from sensors.sensors import parsing_sensor

dfs = Definitions(
    assets=[parsing],
    jobs=[parsing_job],
    schedules=[parsing_schedule],
    sensors=[parsing_sensor]
)
