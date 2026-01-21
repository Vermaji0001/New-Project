from sqlalchemy import Integer,Column,String,ForeignKey
from utils.maindata import Base
from sqlalchemy.orm import relationship




class Traveler(Base):
    __tablename__="travelerregister"
    id=Column(Integer,primary_key=True)
    email=Column(String(20),nullable=False)
    password=Column(String(200),nullable=False)
    profile=relationship("TravelerProfile",back_populates="traveler",cascade="all, delete-orphan")
    booking=relationship("Booking",back_populates="traveler",cascade="all, delete-orphan")

class Otp(Base):
    __tablename__="otpsent"
    id=Column(Integer,primary_key=True)
    email=Column(String(200),nullable=False)
    otp=Column(Integer,nullable=False)  



class TravelerProfile(Base):
    __tablename__="travelerprofile"
    id=Column(Integer,primary_key=True)
    traveler_id=Column(Integer,ForeignKey("travelerregister.id",ondelete="CASCADE"),nullable=False)
    first_name=Column(String(200),nullable=False)
    last_name=Column(String(200),nullable=False)
    dob=Column(String(200),nullable=False)
    mob=Column(String(200),nullable=False)
    email=Column(String(200),nullable=False)
    traveler=relationship("Traveler",back_populates="profile") 
    
      

class Booking(Base):
    __tablename__="bookingdetails"
    id=Column(Integer,primary_key=True)
    traveler_id=Column(Integer,ForeignKey("travelerregister.id",ondelete="CASCADE"),nullable=False)
    flight_id=Column(Integer,nullable=False)
    hotel_id=Column(Integer,nullable=True)
    traveler_name=Column(String(200),nullable=True)
    traveler_email=Column(String(200),nullable=True)
    booking_status=Column(String(200),nullable=True)
    traveler=relationship("Traveler",back_populates="booking",uselist=True)






