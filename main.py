from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel 
from routers.cards import router as cards_router

app = FastAPI()
static_dir = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
app.include_router(cards_router)

@app.get("/")
async def home():
    return {"message": "app is working!"}


die = [
    {
        "dice_id": 333, 
        "cost": 10.25, 
        "color": "Multi Gold/Blue",  
        "category": "D20", 
        "material": "resin", 
        "quanity": 16, 
    }, 
    {
        "dice_id": 222, 
        "cost": 6.15, 
        "color": "Orange", 
        "category": "Counter", 
        "material": "Acrylic", 
        "quanity": 10, 
    }, 
]

class Dice(BaseModel): 
    dice_id: int 
    cost: float 
    color: str
    category: str 
    material: str 
    quanity: int 

# GET method 
# read die 
@app.get("/die")
async def dice(): 
    return die

# POST method 
# create new dice 
@app.post("/die")
async def create_dice(new_dice: Dice): 
    return die.append(new_dice)


# DELETE method 
# delete exisitng dice 
@app.delete("/die/{dice_id}")
async def delete_dice(dice_id: int): 
    for i, dice in enumerate(die): 
        if dice["dice_id"] == dice_id: 
            del die[i]
            return {"message": "Die deleted!"}

# PUT method
# update existing dice 
@app.put("/die/{dice_id}")
async def update_dice(dice_id: int, update: Dice):
    for dice in die: 
        if  dice["dice_id"] == dice_id:
            dice.update(update.model_dump())
            return dice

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
