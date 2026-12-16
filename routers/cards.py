from pathlib import Path

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel 

router = APIRouter(prefix="/cards", tags=["Cards"])

templates_dir = Path(__file__).resolve().parents[1] / "templates"
templates = Jinja2Templates(directory=str(templates_dir))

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

class Card(BaseModel): 
    card_id: int 
    name: str
    cost: float
    mana_cost: str
    rarity: str
    quanity: int 

@router.get("", response_class=HTMLResponse)
async def cards_page(request: Request): 
    return templates.TemplateResponse(
        request=request, 
        name="cards.html", 
        context={"cards": cards}, 
    )
 
# POST method 
# create new card 
@router.post("")
async def create_card(new_card: Card): 
    return cards.append(new_card)

# DELETE method 
# delete care by card id
@router.delete("/{card_id}")
async def delete_card(card_id: int):
    for i, card in enumerate(cards): 
        if card["card_id"] == card_id: 
            del cards[i]
            return {"message": "Card deleted!"}

    raise HTTPException(status_code=404, detail="Card not found")

# PUT method 
# update existing card 
@router.put("/{card_id}", response_model = Card)
async def update_card(card_id: int, update: Card):
    for card in cards: 
        if card["card_id"] == card_id: 
            card.update(update.model_dump())
            return card
    
    raise HTTPException(status_code=404, detail="Card not found")
