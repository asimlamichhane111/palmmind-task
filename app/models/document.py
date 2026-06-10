from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime
from datetime import datetime
from app.database.db import Base

class Document(Base):
    __tablename__="documents"
    id=Column(Integer,primary_key=True,index=True)
    filename=Column(String)
    chunk_strategy=Column(String)
    uploaded_at=Column(DateTime,default=datetime.utcnow)