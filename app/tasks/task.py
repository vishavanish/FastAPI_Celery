from fastapi import  Depends ,HTTPException ,status
from sqlalchemy.orm import Session
from app.database.models import get_db , News
import requests
from dotenv import load_dotenv
import os
from dateutil import parser
from app.celeryUtil.celery_app import app_celery


load_dotenv()
url = os.getenv("API_KEY")



@app_celery.task
def fetch_to_store():
    db_gen = get_db()
    db = next(db_gen)
    print("✅ Running fetch_to_store task")
    try:
        response = requests.get(url=f"https://newsapi.org/v2/everything?q=apple&from=2025-08-02&to=2025-08-02&sortBy=popularity&apiKey={url}")
        if response.status_code != 200:
            raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail="API status response not 200")
        #   /\  return 
        data = response.json()
    except Exception as e:
        raise RuntimeError(f"Failed to fetch News API : {e}")
    
    articles =  data.get('articles')
    if articles is None:
        return "No articles found!! "
    print(f"Fetched {len(articles)} articles from API")
    
    insert_count =0
    for item in articles:
        source_info = item.get('source')
        publishedAt = parser.isoparse(item.get("publishedAt"))
        url_info = item.get("url") 
        if db.query(News).filter_by(url = url_info).first():
            continue
        
        # if db.query(News).filter_by(published_at = publishedAt)
        db_new = News(
            source_id = source_info.get('id') ,
            source_name = source_info.get('name') ,
            author = item.get("author") , 
            title = item.get('title') , 
            description = item.get("description") , 
            url = url_info ,
            url_to_image = item.get("urlToImage") , 
            published_at = publishedAt , 
            content = item.get("content")
            
        )
        db.add(db_new)
        insert_count += 1
        
    db.commit()
   
    return {"detail": f"Inserted {insert_count} new NEWS."}
    
    
    
    