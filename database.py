import os 
from collections.abc import Generator

from dotenv import load_dotenv
from sqlmodel import Session, create_engine

load_dotenv()

database_url = os.getenv("DATABASE_URL")
if not database_url: 
    raise RuntimeError("DATABASE_URL is not set")

connect_args = (
    {"check_same_thread": False}
    if database_url.startswith("sqlite")
    else {}
)

engine = create_engine(database_url, connect_args=connect_args)

def get_session(): 
    with Session(engine) as session: 
        yield session
