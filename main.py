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
def delete_card(card_id: int):
    return {"message": "Card deleted!"}

# PUT method 
# update existing card 
<<<<<<< HEAD
@app.put("/cards/{card_id}")
async def update_card(card_id: int, update: Card):
    for card in cards: 
        if card["card_id"] == card_id: 
            card.update(update.model_dump())
            return card
=======
@app.put("/cards/{card_id}", response_model = Card)
async def update_card(card_id: int, card: Card):
    update_Card_encoded = jsonable_encoder(card)
    cards[card_id] = update_card_encoded
    return update_Card_encoded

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
    return {"message": "Die deleted!"}

# PUT method
# update existing dice 
@app.put("/die/{dice_id}")
async def update_dice(dice_id: int, update: Dice):
    for dice in die: 
        if  dice["dice_id"] == dice_id:
            dice.update(update.model_dump())
            return dice
>>>>>>> 59256c6 (changed cards first card_id: testing purposes)
