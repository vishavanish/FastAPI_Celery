from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from urllib.parse import quote_plus

load_dotenv()
# redis_password = os.getenv("REDIS_PASSWORD")
# redis_password = "A4vphc5gb18u27q4xanol34h2aluqdhzy9ko99r5q9uf7l0ws3o"
password = os.getenv("MYSQL_PASSWORD")
# mysql_password = quote_plus(password)
mysql_password = quote_plus(password)

## Redis Mesaagae conection url
MESSAGE_BROKER_URL ="redis://localhost:6379"
# redis_url = "redis://default:1YkdED6rlO8lBh1CA5CXYlPd4xdpQi0T@redis-12775.crce206.ap-south-1-1.ec2.redns.redis-cloud.com:12775"

# redis-17072.c301.ap-south-1-1.ec2.redns.redis-cloud.com:17072
# redis-12775.crce206.ap-south-1-1.ec2.re/d

## MySQL DATABASE CONECTION AS RESULT DATABASE
RESULT_DATABASE_URL = f"mysql+pymysql://root:{mysql_password}@localhost:3306/fastredis"
RESULT_DB_URL = f"db+mysql://root:{mysql_password}@localhost:3306/fastredis"
engine  = create_engine(RESULT_DATABASE_URL)

localSession = sessionmaker(autoflush= False, autocommit = False , bind= engine)


