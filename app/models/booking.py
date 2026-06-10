from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.database.db import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer,primary_key=True,index=True
    )
    name = Column(String)
    email = Column(String)
    interview_date = Column(String)
    interview_time = Column(String)
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )