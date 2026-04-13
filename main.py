import logging
import os
from scheduler.jobs import run_pipeline, start_scheduler

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    handlers=[
        logging.StreamHandler(),                          
        logging.FileHandler("logs/pipeline.log"),        
    ]
)

logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("Starting Stock Market ETL Pipeline...")

    # Run once immediately on startup
    logger.info("Running initial pipeline fetch...")
    run_pipeline()

    # Then start scheduled runs every 15 minutes
    start_scheduler()
