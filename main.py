from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel 

cards = [
    {
        "card_id": 246, 
        "name": "bard merefolk", 
        "cost": 0.45, 
        "mana_cost": "4Bl", 
        "rarity": "common", 
        "quanity": 8, 
    }, 
     {
        "card_id": 359, 
        "name":"soldier merefolk", 
        "cost": 0.50, 
        "mana_cost": "2W", 
        "rarity": "mythic", 
        "quanity": 2, 
    }, 
]

app = FastAPI()

class Card(BaseModel): 
    card_id: int 
    name: str
    cost: float
    mana_cost: str
    rarity: str
    quanity: int 

# GET method 
# read home 
@app.get("/")
async def home(): 
    return {"message": "app is working!"}

# GET method 
# read cards 
@app.get("/cards")
async def card(): 
    return cards
 
# POST method 
# create new card 
@app.post("/cards")
async def create_card(new_card: Card): 
    return cards.append(new_card)

# DELETE method 
# delete care by card id
@app.delete("/cards/{card_id}")
async def delete_card(card_id: int):
    for i, card in enumerate(cards): 
        if card["card_id"] == card_id: 
            del cards[i]
            return {"message": "Card deleted!"}

# PUT method 
# update existing card 
@app.put("/cards/{card_id}")
async def update_card(card_id: int, update: Card):
    for card in cards: 
        if card["card_id"] == card_id: 
            card.update(update.model_dump())
            return card
