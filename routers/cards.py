from pathlib import Path
from decimal import Decimal 

from fastapi import APIRouter, HTTPException, Request, Depends
from fastapi.responses import HTMLResponse
from sqlmodel import Session, select
from starlette import status
from starlette.responses import Response
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel 

from database import get_session
from models import Card as CardRecord

router = APIRouter(prefix="/cards", tags=["Cards"])

templates_dir = Path(__file__).resolve().parents[1] / "templates"
templates = Jinja2Templates(directory=str(templates_dir))

class Card(BaseModel): 
    name: str
    cost: Decimal
    mana_cost: str
    rarity: str
    quanity: int 

@router.get("", response_class=HTMLResponse)
async def cards_page(
    request: Request,
    session: Session = Depends(get_session),
):
    cards = session.exec(select(CardRecord)).all()
    return templates.TemplateResponse(
        request=request, 
        name="cards.html", 
        context={"cards": cards}, 
    )
 
# POST method 
# create new card 
@router.post("", response_model=Card, status_code=status.HTTP_201_CREATED)
async def create_card(
    new_card: Card, 
    session : Session = Depends(get_session), 
): 
    card = CardRecord(**new_card.model_dump())
    session.add(card)
    session.commit()
    session.refresh(card)
    return card

# DELETE method 
# delete care by card id
@router.delete("/{card_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_card(
    card_id: int, 
     session : Session = Depends(get_session), 
) -> Response:
    card = session.get(CardRecord, card_id)
    if card is None: 
        raise HTTPException(status_code=404, detail="Card not found")

    session.delete(card)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# PUT method 
# update existing card 
@router.put("/{card_id}", response_model=Card)
async def update_card(
    card_id: int, 
    update: Card, 
    session: Session = Depends(get_session)
):
    card = session.get(CardRecord, card_id)
    if card is None: 
        raise HTTPException(status_code=404, detail="Card not found")

    card.name = update.name
    card.cost = update.cost
    card.mana_cost = update.mana_cost
    card.rarity = update.rarity
    card.quanity = update.quanity

    session.add(card)
    session.commit()
    session.refresh(card)
    return card
