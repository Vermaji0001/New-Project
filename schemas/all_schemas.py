from pydantic import BaseModel
from typing import Optional

class TravelerRegisterSchemas(BaseModel):
    email:str
    password:str
    confirm_password:str


class TravelerLoginSchemas(BaseModel):
    email:str
    password:str

class SentOpt(BaseModel):
    email:str



class ResetPassword(BaseModel):
    email:str
    otp:int
    new_password:str
class ChangePassword(BaseModel):
    email:str
    old_password:str
    new_password:str        
    

class HotelSchemas(BaseModel):
    name:str
    guest_rating:str
    room_size:str
    location:str
    amenities:str
    price:int

class FlightSchemas(BaseModel):
    flight_name:str
    departure_location:str
    arrival_location:str
    departure_date:str
    
    departure_time:str
    arrival_time:str
    duration:str
    flight_class:str
    ticket_price:int  



class TravelerProfileSchemas(BaseModel):
    traveler_id:int
    first_name:str
    last_name:str
    dob:str
    mob:str
    email:str   



class ChnageProfile(BaseModel):    
    first_name:Optional[str]=None
    last_name:Optional[str]=None
    dob:Optional[str]=None
    mob:Optional[str]=None
    email:Optional[str]=None  
    
class SearchingFlight(BaseModel):
    destination:str
    departing_location:str
    departure_date:str

class BookingSchemas(BaseModel):
    traveler_id:int
    flight_id:int
    hotel_id:Optional[int]=0  

class BookingCancelSchemas(BaseModel):
    traveler_id:int
    flight_id:int    
