

# from celery.schedules import crontab
# from datetime import datetime, timedelta
# from app.celeryUtil.celery_app import app_celery




# task_schedule = app_celery.conf.beat_schedule = {
#     "fetch-news-every-minute": {
#         'task': "app.celeryUtil.tasks.fetch_to_store",
#         'schedule':crontab()  #timedelta(minutes=1)
#         # 'args': (16, 16),
#     },
# }