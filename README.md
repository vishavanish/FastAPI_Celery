# FastAPI News Fetcher 
# 📰 FastAPI News Fetcher

A simple FastAPI project that fetches the latest news from the [News API](https://newsapi.org/) and stores them in a MySQL database.  
This project uses Celery to automate the news fetching every minute.

---

## 📦 Features
- FastAPI backend
- Periodic news fetching using Celery (every minute)
- MySQL database integration
- Store and retrieve news articles via API

---

## ⚙️ Requirements
- Python 3.11+
- MySQL
- Redis (for Celery broker)
- News API key (get yours free from [https://newsapi.org/](https://newsapi.org/))

---

## 🚀 Setup Guide

### 1️⃣ Clone the repository
git clone https://github.com/vishavanish/FastAPI_Celery.git


2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Set up the MySQL database

DATABASE_URL=mysql+pymysql://username:password@localhost:3306/news_db
NEWS_API_KEY=your_news_api_key
MESSAGE_BROKER_URL=redis://localhost:6379/0 ###redis database url
RESULT_DATABASE_URL= "mysql+pymysql://root:{mysql_password}@localhost:{portNo}/fastredis"  ## MySQL datbase to store the api response
RESULT_DB_URL="db+mysql://root:{mysql_password}@localhost:{portNo.}/fastredis"  ## MySQL datbase to store the CELERY Wroker  response

🏃 Running the project

Start FastAPI server:
uvicorn app.main:app --reload

Start Celery worker:

->  celery -A app.celery_worker.celery worker --loglevel=info --pool=solo

Start Celery beat (to run periodic tasks):

->  celery -A app.celery_worker.celery beat --loglevel=info


🔁 How it works
Every minute, Celery runs a task to call the News API.

The task saves fetched news articles to the MySQL database.

The FastAPI backend provides endpoints to view or manage stored news.


📂 Project structure


app/
 ├── route/                # FastAPI routes
 ├── task/               # Task for celery
 ├── database/             # SQLAlchemy models
 ├── services/           # News API client, celery tasks
 ├── celeryUtil/   # Celery setup
 └── main.py             # FastAPI app entry
 └── requirements.txt             # All package & lib in requirements

####
🛠️ Tech Stack
    FastAPI

    Celery

    MySQL

    SQLAlchemy

    Redis (as Celery broker)

    News API




✨ Credits
Built with ❤️ using FastAPI and Celery.