from pathlib import Path 

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel 

router = APIRouter(prefix="/sleeves", tags=["Sleeves"])

templates_dir = Path(__file__).resolve().parents[1] / "templates"
templates = Jinja2Templates(directory=str(templates_dir))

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
@router.get("", response_class=HTMLResponse)
async def sleeves_page(request: Request): 
    return templates.TemplateResponse(
        request=request, 
        name="sleeves.html", 
        context={"sleeves": sleeves}
    )

# POST
# create sleeve
@router.post("")
async def create_sleeve(new_sleeve: Sleeve): 
    return sleeves.append(new_sleeve)

# DELETE
# delete sleeve
@router.delete("/{sleeve_id}")
async def delete_sleeve(sleeve_id: int): 
    for i, sleeve in enumerate(sleeves): 
        if sleeve["sleeve_id"] == sleeve_id: 
            del sleeves[i]
            return {"message": "Sleeve deleted!"}
    
    raise HTTPException(status_code=404, detail="Sleeve not found") # sleeve id not found 

# PUT 
# update existing sleeve dict
@router.put("/{sleeve_id}", response_model = Sleeve)
async def update_sleeves(sleeve_id: int, update: Sleeve): 
    for sleeve in sleeves: 
        if sleeve["sleeve_id"] == sleeve_id: 
            sleeve.update(update.model_dump())
            return sleeve
    
    raise HTTPException(status_code=404, detail="Sleeve not found") # sleeve id not found 
