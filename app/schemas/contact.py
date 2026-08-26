from sqlmodel import SQLModel


class ContactCreate(SQLModel):
    First_name: str
    Last_Name: str
    Message: str 