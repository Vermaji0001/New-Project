from sqlalchemy.orm import Session
from fastapi import HTTPException
from modals.flight import Flight





def create_flight(data,db:Session):
    if not data:
        raise HTTPException(status_code=404,detail="not data found")
    xyz=Flight(flight_name=data.flight_name,
               departure_location=data.departure_location,
               arrival_location=data.arrival_location,
               departure_date=data.departure_date,
               departure_time=data.departure_time,
               arrival_time=data.arrival_time,
               duration=data.duration,
               flight_class=data.flight_class,
               ticket_price=data.ticket_price)
    db.add(xyz)
    db.commit()
    db.refresh(xyz)
    return {"msg":"flight data push"}
    