from fastapi import APIRouter
from sqlmodel import Session
from app.schemas.contact import ContactCreate

from app.database.db  import engine
from app.models.contact import  Contact


router = APIRouter()


@router.post("/Contact")
def send_message(message: Contact):

    with Session(engine) as session:
        session.add(message)
        session.commit()

    return {"message": "Message sent successfully"}