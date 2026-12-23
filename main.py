from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel 
from sqlmodel import SQLModel
from database import engine
from models import Dice, Card
from routers.cards import router as cards_router
from routers.dice import router as dice_router
from routers.sleeves import router as sleeves_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)
static_dir = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

app.include_router(cards_router)
app.include_router(dice_router)
app.include_router(sleeves_router)

@app.get("/")
async def home():
    return {"message": "app is working!"}