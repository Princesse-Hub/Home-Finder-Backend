from sqlmodel import SQLModel, Field


class Register(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str | None = Field(default=None, index=True)
    email: str = Field(index=True)
    password: str = Field(index=True)