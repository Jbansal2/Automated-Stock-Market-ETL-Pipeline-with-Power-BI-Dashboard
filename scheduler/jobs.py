from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.events import EVENT_JOB_EXECUTED, EVENT_JOB_ERROR
import logging

from pipeline.extract import fetch_data
from pipeline.transform import transform
from pipeline.load import load_to_db
from config.settings import SYMBOLS, FETCH_INTERVAL_MINUTES, DB_URL

logger = logging.getLogger(__name__)


def run_pipeline():
    """Full ETL pipeline: Extract → Transform → Load"""
    logger.info("=" * 50)
    logger.info("Pipeline run started")
    try:
        raw_df = fetch_data(SYMBOLS)

        clean_df = transform(raw_df)

        inserted, skipped = load_to_db(clean_df, DB_URL)

        logger.info(f"Pipeline run complete. Inserted: {inserted}, Skipped: {skipped}")
        logger.info("=" * 50)

    except Exception as e:
        logger.error(f"Pipeline failed: {e}", exc_info=True)


def job_listener(event):
    if event.exception:
        logger.error(f"Job {event.job_id} FAILED")
    else:
        logger.info(f"Job {event.job_id} executed successfully")


def start_scheduler():
    scheduler = BlockingScheduler()

    scheduler.add_listener(job_listener, EVENT_JOB_EXECUTED | EVENT_JOB_ERROR)

    # Schedule the pipeline
    scheduler.add_job(
        run_pipeline,
        trigger="interval",
        minutes=FETCH_INTERVAL_MINUTES,
        id="stock_etl_job",
        name="Stock ETL Pipeline",
        max_instances=1,          
        misfire_grace_time=60,    
    )

    logger.info(f"Scheduler started. Pipeline will run every {FETCH_INTERVAL_MINUTES} minutes.")
    logger.info(f"Tracking symbols: {SYMBOLS}")

    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped.")
