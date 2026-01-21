from fastapi import APIRouter,Depends
from controller.flight import create_flight
from schemas.all_schemas import FlightSchemas
from sqlalchemy.orm import Session
from utils.maindata import get_db
router=APIRouter()


@router.post("/flight")
def flight_create(data:FlightSchemas,db:Session=Depends(get_db)):
    final=create_flight(data,db)
    return final