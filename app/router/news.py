from fastapi import APIRouter, status ,HTTPException
from app.tasks.task import fetch_to_store
from celery.result import AsyncResult
from app.celeryUtil.celery_app import app_celery
router = APIRouter(
    prefix="/app",
    tags=['News_API'] )

@router.post("/fetch-store")
def fetch_in_background():
    fetch_to_store.delay()
    return {"msg": "Task has been queued/Background :) "}


@router.get("/check-task-status/{task_id}")
def get_task_status(task_id: str):
    
    result = AsyncResult(task_id, app=app_celery)
    if result is None:
        raise HTTPException(staus = status.HTTP_404_NOT_FOUND,
                            detail="result is failed!!")
    # result = AsyncResult(task_id, app=app_celery)

    response = {
        "task_id": task_id,
        "status": result.status,
        "successful": result.successful(),
        "ready": result.ready()
    }

    if result.ready():
        response["result"] = result.result

    return response