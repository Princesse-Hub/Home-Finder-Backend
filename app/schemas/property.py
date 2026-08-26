from sqlmodel import SQLModel


class PropertyCreate(SQLModel):
    Property_Name: str
    Price: float
    Property_Type: str
    Number_Of_Bedrooms: int
    Short_Description: str
    Images: str