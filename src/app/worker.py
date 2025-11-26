from app.core.celery_app import celery_app

# Import tasks from all domains to ensure they are registered
from app.domains.items import tasks as item_tasks

# You can also define global tasks here if needed, but domain tasks are preferred

