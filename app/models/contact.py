from sqlmodel import SQLModel, Field


class Contact(SQLModel, table=True):

    id: int | None = Field(default=None, primary_key=True)
    First_name: str = Field(index=True)
    Last_Name: str = Field(index=True)
    Message: str = Field(index=True) 