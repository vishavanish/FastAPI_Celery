# from datetime import datetime ,timedelta
# from celery import Celery
# from app.database.dbconnection import MESSAGE_BROKER_URL ,RESULT_DB_URL
# import time

# from app.celeryUtil import celeryconfig




# app_celery = Celery('app',
#                 broker=MESSAGE_BROKER_URL,
#                 backend= RESULT_DB_URL,
#                 include=['app.tasks.task']
#                 )



# # @celery.task
# # def dis(x, y):
    
# #     i =0
# #     while i <= 5:
# #         time.sleep(5)
# #         print("task proccessing...")
# #         i += 1
# #     return x**2, y**2


# app_celery.config_from_object(celeryconfig)
# app_celery.conf.timezone = 'UTC'


# if __name__ == '__main__':
#     app_celery.start()


from celery import Celery
from celery.schedules import crontab
from app.database.dbconnection import MESSAGE_BROKER_URL, RESULT_DB_URL
from app.celeryUtil import celeryconfig

# Create the Celery app
app_celery = Celery(
    'app',
    broker=MESSAGE_BROKER_URL, 
    backend=RESULT_DB_URL, 
    include=['app.tasks.task']
)

# Load additional config (like timezone) from celeryconfig
# app_celery.config_from_object(celeryconfig)

# Set timezone
app_celery.conf.timezone = 'UTC'

# Beat schedule defined directly here to avoid circular import
# app_celery.conf.beat_schedule = {
#     "fetch-news-every-minute": {
#         'task': "app.celeryUtil.tasks.fetch_to_store",
#         'schedule': crontab(minute='*'),
#     },
# }
app_celery.conf.beat_schedule = {
    "fetch-news-every-minute": {
        'task': "app.tasks.task.fetch_to_store",
        'schedule':crontab()  #timedelta(minutes=1)
        # 'args': (16, 16),
    },
}

if __name__ == '__main__':
    app_celery.start()
