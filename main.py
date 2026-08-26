from fastapi import FastAPI

from app.database.db import create_db_and_tables
from app.routers.register import router
from app.routers.property import router as property_router
from app.routers.contact import router as contact_router


app = FastAPI()


@app.on_event("startup")
def startup():
    create_db_and_tables()


app.include_router(router)
app.include_router(property_router)
app.include_router(contact_router)


@app.get("/")
def home():
    return {"message": "Welcome to Home Finder"} 