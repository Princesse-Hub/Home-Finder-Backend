from sqlmodel import SQLModel, Field


class Property(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    Property_Name: str = Field(index=True)
    Price: float = Field(index=True)
    Property_Type: str = Field(index=True)
    Number_Of_Bedrooms: int = Field(index=True)
    Short_Description: str = Field(index=True)
    Images: str | None = Field( default=None, index=True) 

class PropertyCreate(SQLModel):
    Property_Name: str
    Price: float
    Property_Type: str
    Number_Of_Bedrooms: int
    Short_Description: str
    Images: str    