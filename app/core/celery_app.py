from celery import Celery
from celery.schedules import crontab
from app.config import settings
celery_app = Celery("gemini", broker=settings.redis_url, backend=settings.redis_url, include=["app.tasks.trading_tasks"])
celery_app.conf.update(task_serializer="json", accept_content=["json"], timezone="Asia/Kolkata", enable_utc=True)
celery_app.conf.beat_schedule = {
    "drift_check_every_6h": {"task": "app.ml.retrain_pipeline.check_and_retrain", "schedule": crontab(hour="*/6")},
    "compliance_monthly": {"task": "app.compliance.monthly_report.save_report", "schedule": crontab(day_of_month=1, hour=0)}
}
