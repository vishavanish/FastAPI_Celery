
from fastapi import FastAPI
from app.database.dbconnection import MESSAGE_BROKER_URL 
from app.database.models import create_table
from redis.asyncio import Redis
from app.router import news

create_table()

redis = Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)
app = FastAPI()

# @app.lifespan("startup")
# async def startup_event():
#     print("Server start ho gaya!")

# @app.lifespan("shutdown")
# async def shutdown_event():
#     print("Server band ho raha hai!")

app.include_router(news.router)

@app.get('/')
def index():
    return{"Message": "Welcome! My task has been assigned by Houzeo."}


@app.get('/redis')
async def index():
    await redis.set("test", "value-from-redis")
    value = await redis.get("test")
    value1 = await redis.get("name")
    return {"value": value ,"value1": value1}

