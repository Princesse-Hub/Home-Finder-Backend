from sqlmodel import SQLModel, create_engine
from app.models.register import Register
from app.models.property import Property
from app.models.contact import Contact


DATABASE_URL = "sqlite:///./Home_Finder.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)