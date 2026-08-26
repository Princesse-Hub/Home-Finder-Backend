from fastapi import APIRouter
from sqlmodel import Session, select
from app.schemas.property import PropertyCreate

from app.database.db import engine
from app.models.property import Property


router = APIRouter()

#get a new property
@router.get("/properties")
def get_properties():

    with Session(engine) as session:
        properties = session.exec(select(Property)).all()

    return properties

#post new property 
 
@router.post("/properties")
def create_property(property: PropertyCreate):

    new_property = Property(
        Property_Name=property.Property_Name,
        Price=property.Price,
        Property_Type=property.Property_Type,
        Number_Of_Bedrooms=property.Number_Of_Bedrooms,
        Short_Description=property.Short_Description,
        Images=property.Images
    )

    with Session(engine) as session:
        session.add(new_property)
        session.commit()
        session.refresh(new_property)

        return new_property 