from sqlalchemy.orm import DeclarativeBase
from app.database.dbconnection import localSession ,engine
from sqlalchemy import Text,String,Integer, Column, DateTime
class Base(DeclarativeBase):
    
    pass


class News(Base):
    __tablename__  = 'news'
    
    id = Column(Integer, autoincrement= True , primary_key= True, index= True)
    source_id = Column(String(255),nullable= True, default= None) ##default size 255
    source_name = Column(String(355), nullable= True)
    author = Column(String(355), nullable= True)
    title = Column(String(455))
    description = Column(Text, nullable= True)
    url = Column(String(767) , nullable= True ) #unique
    url_to_image = Column(Text, nullable= True)
    published_at = Column(DateTime(timezone=True))
    content = Column(Text, nullable= True)
    
    
    
def get_db():
    db = localSession()
    try:
        yield db
    finally:
        db.close()
        
def create_table():
    Base.metadata.create_all(engine)