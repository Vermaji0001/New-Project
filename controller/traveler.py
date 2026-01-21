from sqlalchemy.orm import Session
from modals.traveler import Traveler,Otp,TravelerProfile,Booking
from fastapi import HTTPException
from utils.regular import hash_password,verify_passowrd
import random
from modals.flight import Flight
from modals.hotel import Hotel




# Traveler Register

s=["#","$","&"]
def traveler_register(data,db:Session):
    traveler=db.query(Traveler).filter(Traveler.email==data.email).first()
    if traveler:
        raise HTTPException(status_code=404,detail="Already user exists")
    if data.password==data.confirm_password:
        for i in s:
            if i in data.password:
               if len(data.password)>=8:
                  hash=hash_password(data.password)
                  xyz=Traveler(email=data.email,password=hash)
                  db.add(xyz)
                  db.commit()
                  db.refresh(xyz)
                  return {"msg":"Register Traveler"}
               raise HTTPException(status_code=404,detail="Length of password less than 8")
        raise HTTPException(status_code=404,detail="Use special crackter in Password")
    raise HTTPException(status_code=404,detail="Not confirm your password")



# Traveler Login

def traveler_login(data,db:Session):
    traveler=db.query(Traveler).filter(Traveler.email==data.email).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Email not match")
    verify=verify_passowrd(data.password,traveler.password)
    if not verify:
        raise HTTPException(status_code=404,detail="Not match your password")
    return {"msg":"Traveler Login"}




# Sent Otp for Reset Password

def sent_opt(data,db:Session):
    traveler=db.query(Traveler.email==data.email).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Not match your email")
    otp=random.randint(11111,99999)
    xyz=Otp(email=data.email,otp=otp)
    db.add(xyz)
    db.commit()
    db.refresh(xyz)
    return {"msg":f"Sent otp this {data.email}",
            "Otp":otp}




#Reset Password

s=["@","#","$","&"]
def reset_password(data,db:Session):
    traveler=db.query(Traveler).filter(Traveler.email==data.email).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Not match your email")
    otp=db.query(Otp).filter(Otp.email==data.email).first()
    if not otp:
        raise HTTPException(status_code=404,detail="Not email match ")
    if data.otp==otp.otp:
        for i in s:
            if i in data.new_password:
                if len(data.new_password)>=8:
                    hash_pass=hash_password(data.new_password)
                    traveler.password=hash_pass
                    db.commit()
                    db.delete(otp)
                    db.commit()
                    return {"msg":"Reset your password"}
                raise HTTPException(status_code=404,detail="Your password length less than 8")
        raise HTTPException(status_code=404,detail="USE SPECAIL CRACKTER")
    raise HTTPException (status_code=404,detail="Not match your otp")


#Change Password From old passowrd

s=["@","#","$","&"]
def change_password(data,db:Session):
    traveler=db.query(Traveler).filter(Traveler.email==data.email).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Not match your email")
    verify=verify_passowrd(data.old_password,traveler.password)
    if not verify:
        raise HTTPException(status_code=404,detail="Not match your old password")
    for i in s:
        if i in data.new_password:
            if len(data.new_password)>=8:
                hash=hash_password(data.new_password)
                traveler.password=hash
                db.commit()
                return {"msg":"Change your password"}
            raise HTTPException(status_code=404,detail="Length of password less than 8")
    raise HTTPException(status_code=404,detail="Use special crackter")
    
    
    
# Traveler profile create   

def traveler_profile(data,db:Session):
    profile=db.query(TravelerProfile).filter(TravelerProfile.id==data.traveler_id).first()
    if profile:
        raise HTTPException(status_code=404,detail="Traveler is already exists")
    traveler=db.query(Traveler).filter(Traveler.id==data.traveler_id).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Not traveler found")
    xyz=TravelerProfile(traveler_id=data.traveler_id,
                        first_name=data.first_name,
                        last_name=data.last_name,
                        dob=data.dob,
                        mob=data.mob,
                        email=data.email)
    db.add(xyz)
    db.commit()
    db.refresh(xyz)
    return {"msg":"Create profile"}


#Get Profile

def profile_get(id,db:Session):
    profile=db.query(TravelerProfile).filter(TravelerProfile.traveler_id==id).first()
    if not profile:
        raise HTTPException(status_code=404,detail='Not create profile')
    return profile



# change Profile Data

def change_profile_data(id,data,db:Session):
      profile=db.query(TravelerProfile).filter(TravelerProfile.traveler_id==id).first()
      if not profile:
          raise HTTPException(status_code=404,detail="Not found profile")
      updatedata=data.dict(exclude_unset=True)
      for keys,value in updatedata.items():
          setattr(profile,keys,value)
      db.commit()
      db.refresh(profile)
      return {"msg":"change profile"}


#Searching Flights with hotels

def searching_flight(data,db:Session):
    flight=db.query(Flight).filter(Flight.departure_location==data.destination).first()
    if not flight:
        raise HTTPException(status_code=404,detail="No flight from to ")
    if data.departing_location==flight.arrival_location:
        if data.departure_date==flight.departure_date:
            hotel=db.query(Hotel).filter(Hotel.location==data.departing_location).first()
            if not hotel:
                return {"msg":"Your Flight",
                        "flight":flight,
                        "hotel":"this location hotel not found"}
            return   {"msg":"Your Flight",
                        "flight":flight,
                        "hotel":hotel} 
        raise HTTPException(status_code=404,detail="There are no flight on this day") 
    raise HTTPException(status_code=404,detail="There are no flights to this place")




#Booking flight with hotel

s="booking succesfully"
def booking(data,db:Session):
    traveler=db.query(TravelerProfile).filter(TravelerProfile.traveler_id==data.traveler_id).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Not traveler")
    flight=db.query(Flight).filter(Flight.id==data.flight_id).first()
    if not flight:
        raise HTTPException(status_code=404,detail="Not flight")
    hotel=db.query(Hotel).filter(Hotel.id==data.hotel_id).first()
    if hotel or not hotel:
        xyz=Booking(traveler_id=data.traveler_id,
                    flight_id=data.flight_id,
                    hotel_id=data.hotel_id,
                    traveler_name=traveler.first_name,
                    traveler_email=traveler.email,
                    booking_status=s)
        db.add(xyz)
        db.commit()
        db.refresh(xyz)
        return {"msg":"Booking details",
                "flight":data.flight_id,
                "departrue_location":flight.departure_location,
                "arrival_location":flight.arrival_location,
                "hotel":hotel.name,
                "name":traveler.first_name,
                "email":traveler.email,
                "booking_status":s}
    raise HTTPException(status_code=404,detail="Data not found")
    


# Get All booking history of Traveler

def get_all_booking_history(id,db:Session):
        booking=db.query(Booking).filter(Booking.traveler_id==id).all()
        if not booking:
            raise HTTPException(status_code=404,detail="Not booking history")
        return booking


# Booking Cancel

def cancel_booking(data,db:Session):
    traveler=db.query(Traveler).filter(Traveler.id==data.traveler_id).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Not traveler")
    booking=db.query(Booking).filter(Booking.traveler_id==data.traveler_id).first()
    if booking:
        if data.flight_id==booking.flight_id:
            db.delete(booking)
            db.commit()
            return {"msg":"Cancel your ticket"}
        raise HTTPException (status_code=404,detail="Not your booking")
    raise HTTPException(status_code=404,detail="Not flight data")




# Delete Traveler


def traveler_delete(id,db:Session):
    traveler=db.query(Traveler).filter(Traveler.id==id).first()
    if not traveler:
        raise HTTPException(status_code=404,detail="Not Traveler")
    db.delete(traveler)
    db.commit()
    return {"msg":"delete traveler"}