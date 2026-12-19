from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel 
from sqlmodel import SQLModel
from database import engine
from models import DieRecord
from routers.cards import router as cards_router
from routers.dice import router as dice_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)
static_dir = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

app.include_router(cards_router)
app.include_router(dice_router)

@app.get("/")
async def home():
    return {"message": "app is working!"}


sleeves = [
    {
        "sleeve_id": 101, 
        "cost": 12.11, 
        "color": "apple green", 
        "finish": "matte", 
        "quanity": 15, 
    }, 
    {
       "sleeve_id": 102, 
        "cost": 14.15, 
        "color": "ruby red", 
        "finish": "sparkle", 
        "quanity": 12,  
    }, 
]

class Sleeve(BaseModel): 
    sleeve_id: int 
    cost: float
    color: str
    finish: str
    quanity: int

# GET 
# show sleeves
@app.get("/sleeves")
async def sleeve(): 
    return sleeves

# POST
# create sleeve
@app.post("/sleeves")
async def create_sleeve(new_sleeve: Sleeve): 
    return sleeves.append(new_sleeve)

# DELETE
# delete sleeve
@app.delete("/sleeves/{sleeve_id}")
async def delete_sleeve(sleeve_id: int): 
    for i, sleeve in enumerate(sleeves): 
        if sleeve["sleeve_id"] == sleeve_id: 
            del sleeves[i]
        return {"message": "Sleeve deleted!"}

# PUT 
# update existing sleeve dict
@app.put("/sleeves/{sleeve_id}")
async def update_sleeves(sleeve_id: int, update: Sleeve): 
    for sleeve in sleeves: 
        if sleeve["sleeve_id"] == sleeve_id: 
            sleeve.update(update.model_dump())
            return sleeve
