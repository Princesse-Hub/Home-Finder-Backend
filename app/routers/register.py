from fastapi import APIRouter
from sqlmodel import Session
from app.schemas.register import  RegisterCreate
from pydantic import EmailStr

from app.database.db import engine
from app.models.register import Register


router = APIRouter()


@router.post("/users/register")
def register_user(user: Register):

    with Session(engine) as session:
        session.add(user)
        session.commit()

    return {"message": "User registered successfully"}