from sqlalchemy.orm import Session
from fastapi import HTTPException
from modals.hotel import Hotel



def hotel_create(data,db:Session):
    if not data:
        raise HTTPException(status_code=404,detail="not data found")
    xyz=Hotel(name=data.name,
              guest_rating=data.guest_rating,
              room_size=data.room_size,
              location=data.location,
              amenities=data.amenities,
              price=data.price)
    db.add(xyz)
    db.commit()
    db.refresh(xyz)
    return {"msg":"hotel create"}