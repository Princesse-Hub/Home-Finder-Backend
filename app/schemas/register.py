from sqlmodel import SQLModel


class RegisterCreate(SQLModel):
    username: str
    email: Emailstr
    password: str