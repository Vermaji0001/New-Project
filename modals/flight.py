from utils.maindata import Base
from sqlalchemy import Integer,String,Column


class Flight(Base):
    __tablename__="flight"
    id=Column(Integer,primary_key=True)
    flight_name=Column(String(20),nullable=False)
    departure_location=Column(String(200),nullable=False)
    arrival_location=Column(String(200),nullable=False)
    departure_date=Column(String(200),nullable=False)
    departure_time=Column(String(200),nullable=False)
    arrival_time=Column(String(200),nullable=False)
    duration=Column(String(200),nullable=False)
    flight_class=Column(String(200),nullable=False)
    ticket_price=Column(Integer,nullable=False)

    


