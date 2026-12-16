from pathlib import Path 

from fastapi import APIRouter, HTTPException, Request 
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates 
from pydantic import BaseModel

router = APIRouter(prefix="/die", tags=["Die"])

templates_dir = Path(__file__).resolve().parents[1] / "templates"
templates = Jinja2Templates(directory=str(templates_dir))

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
@router.get("", response_class=HTMLResponse)
async def die_Page(request: Request): 
    return templates.TemplateResponse(
        request=request, 
        name="dice.html", 
        context={"die": die}, 
    )

# POST method 
# create new dice 
@router.post("")
async def create_dice(new_dice: Dice): 
    return die.append(new_dice)


# DELETE method 
# delete exisitng dice 
@router.delete("/{dice_id}")
async def delete_dice(dice_id: int): 
    for i, dice in enumerate(die): 
        if dice["dice_id"] == dice_id: 
            del die[i]
            return {"message": "Die deleted!"}

    raise HTTPException(status_code=404, detail="Die not found")

# PUT method
# update existing dice 
@router.put("/{dice_id}", response_model = Dice)
async def update_dice(dice_id: int, update: Dice):
    for dice in die: 
        if  dice["dice_id"] == dice_id:
            dice.update(update.model_dump())
            return dice

    raise HTTPException(status_code=404, detail="Die not found")