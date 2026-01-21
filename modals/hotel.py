from utils.maindata import Base
from sqlalchemy import Integer,String,Column


class Hotel(Base):
    __tablename__="hotel"
    id=Column(Integer,primary_key=True)
    name=Column(String(400),nullable=False)
    guest_rating=Column(String(200),nullable=False)
    room_size=Column(String(200),nullable=False)
    location=Column(String(200),nullable=False)
    amenities=Column(String(200),nullable=False)
    price=Column(Integer,nullable=False)