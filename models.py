from sqlalchemy import Column,String,Integer
from database import Base

class Books(Base):
    __tablename__ = "books"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
