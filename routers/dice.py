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
from models import DieRecord

router = APIRouter(prefix="/die", tags=["Die"])

templates_dir = Path(__file__).resolve().parents[1] / "templates"
templates = Jinja2Templates(directory=str(templates_dir))

class Dice(BaseModel): 
    cost: Decimal  
    color: str
    category: str 
    material: str 
    quanity: int 

# GET method 
# read die 
@router.get("", response_class=HTMLResponse)
async def die_Page(
    request: Request, 
    session: Session = Depends(get_session)
):
    dice = session.exec(select(DieRecord)).all()
    return templates.TemplateResponse(
        request=request, 
        name="dice.html", 
        context={"die": dice}, 
    )

# POST method 
# create new dice 
@router.post("", response_model=DieRecord, status_code=status.HTTP_201_CREATED)
async def create_dice(
    new_dice: Dice, 
    session: Session = Depends(get_session), 
): 
    die = DieRecord(**new_dice.model_dump())
    session.add(die)
    session.commit()
    session.refresh(die)
    return die 


# DELETE method 
# delete exisitng dice 
@router.delete("/{dice_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_dice(
    dice_id: int, 
    session: Session = Depends(get_session), 
) -> Response:  
    die = session.get(DieRecord, dice_id)
    if die is None: 
        raise HTTPException(status_code=404, detail="Die not found")
    
    session.delete(die)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# PUT method
# update existing dice 
@router.put("/{dice_id}", response_model=DieRecord)
async def update_dice(
    dice_id: int, 
    update: Dice, 
    session: Session = Depends(get_session), 
):
    die = session.get(DieRecord, dice_id)
    if die is None: 
        raise HTTPException(status_code=404, detail="Die not found")
    
    die.cost = update.cost 
    die.color = update.color 
    die.category = update.category
    die.quanity = update.quanity
    die.material = update.material 

    session.add(die)
    session.commit()
    session.refresh(die)
    return die 