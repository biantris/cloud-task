from celery import shared_task
from celery.utils.log import get_task_logger

logger = get_task_logger(__name__)


@shared_task
def record_task_completion(task_id):
    logger.info("task_completion_processed task_id=%s", task_id)
