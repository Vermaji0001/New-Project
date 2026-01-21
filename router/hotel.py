from fastapi import APIRouter
from schemas.all_schemas import HotelSchemas
from sqlalchemy.orm import Session
from fastapi import Depends
from utils.maindata import get_db
from controller.hotel import hotel_create
router=APIRouter()

@router.post("/hotel")
def create_hotel(data:HotelSchemas,db:Session=Depends(get_db)):
    final=hotel_create(data,db)
    return final



