from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel 

cards = [
    {
        "name": "bard merefolk", 
        "cost": 0.45, 
        "mana_cost": "4Bl", 
        "rarity": "common", 
        "quanity": 8, 
    }, 
     {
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
def delete_card(card_id: int):
    return {"message": "Card deleted!"}

# PUT method 
# update existing card 
@app.put("/cards/{card_id}", response_model = Card)
async def update_card(card_id: int, card: Card):
    update_Card_encoded = jsonable_encoder(card)
    cards[card_id] = update_card_encoded
    return update_Card_encoded