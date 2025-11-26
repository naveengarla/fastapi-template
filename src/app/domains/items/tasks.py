import time
from app.core.celery_app import celery_app
from structlog import get_logger

logger = get_logger()

@celery_app.task(acks_late=True)
def process_item_task(item_id: int, action: str) -> str:
    """
    Sample background task specific to the Items domain.
    """
    logger.info(f"Starting background processing for item {item_id} with action {action}")
    time.sleep(10) # Simulate expensive processing (e.g., image resizing, report generation)
    result = f"Item {item_id} processed: {action} completed"
    logger.info(result)
    return result
