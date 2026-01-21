from fastapi import APIRouter,Depends
from controller.traveler import traveler_register,traveler_login,change_password,sent_opt,reset_password,traveler_profile,profile_get,change_profile_data,searching_flight,booking,get_all_booking_history,cancel_booking,traveler_delete
from schemas.all_schemas import TravelerLoginSchemas,ChangePassword,ResetPassword,SentOpt,TravelerRegisterSchemas,TravelerProfileSchemas,ChnageProfile,SearchingFlight,BookingSchemas,BookingCancelSchemas
from sqlalchemy.orm import Session
from utils.maindata import get_db


router=APIRouter()


# Traveler Register

@router.post("/register")
def register_traveler(data:TravelerRegisterSchemas,db:Session=Depends(get_db)):
    final=traveler_register(data,db)
    return final


# Traveler Login

@router.get("/login")
def login_traveler(data:TravelerLoginSchemas,db:Session=Depends(get_db)):
    final=traveler_login(data,db)
    return final


# Sent Otp for Reset Password

@router.post("/sentotp")
def otp_sent(data:SentOpt,db:Session=Depends(get_db)):
    final=sent_opt(data,db)
    return final


#Reset Password

@router.patch("/resetpassword")
def password_reset(data:ResetPassword,db:Session=Depends(get_db)):
    final=reset_password(data,db)
    return final


#Change Password From old passowrd

@router.patch("/changepassword")
def password_change(data:ChangePassword,db:Session=Depends(get_db)):
    final=change_password(data,db)
    return final    

# Traveler profile create 

@router.post("/profile")
def create_profile(data:TravelerProfileSchemas,db:Session=Depends(get_db)):
    final=traveler_profile(data,db)
    return final


#Get Profile

@router.get("/getprofile/{id}")
def profile_get_by_id(id:int,db:Session=Depends(get_db)):
    final=profile_get(id,db)
    return final


# change Profile Data

@router.patch("/changeprofile/{id}")
def profile_change_data(id:int,data:ChnageProfile,db:Session=Depends(get_db)):
    final=change_profile_data(id,data,db)
    return final


#Searching Flights with hotels

@router.get("/searchingflight")
def flight_get(data:SearchingFlight,db:Session=Depends(get_db)):
    final=searching_flight(data,db)
    return final


#Booking flight with hotel

@router.post("/booking")
def booking_details(data:BookingSchemas,db:Session=Depends(get_db)):
    final=booking(data,db)
    return final


# Get All booking history of Traveler

@router.get("/getbooking/{id}")
def get_booking(id:int,db:Session=Depends(get_db)):
    final=get_all_booking_history(id,db)
    return final



# Booking Cancel

@router.delete("/cancelbooking")
def ticket_cancel(data:BookingCancelSchemas,db:Session=Depends(get_db)):
    final=cancel_booking(data,db)
    return final


# Delete Traveler

@router.delete("/deletetraveler/{id}")
def traveler_delete_by_id(id:int,db:Session=Depends(get_db)):
    final=traveler_delete(id,db)
    return final


    