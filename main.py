from router.traveler import router as traveler_router
from router.flight import router as hotel_router
from router.hotel import router as flight_router
from utils.maindata import Base,engine
from modals import traveler
from modals import hotel
from modals import flight


from fastapi import FastAPI

app=FastAPI()
app.include_router(traveler_router)
app.include_router(hotel_router)
app.include_router(flight_router)

@app.on_event("startup")
def make_table():
    Base.metadata.create_all(bind=engine)