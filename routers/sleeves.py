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
from models import Sleeve as SleeveRecord

router = APIRouter(prefix="/sleeves", tags=["Sleeves"])

templates_dir = Path(__file__).resolve().parents[1] / "templates"
templates = Jinja2Templates(directory=str(templates_dir))

class Sleeve(BaseModel):  
    cost: Decimal
    color: str
    finish: str
    quanity: int


# GET 
# show sleeves
@router.get("", response_class=HTMLResponse)
async def sleeves_page(
    request: Request, 
    session: Session = Depends(get_session)
):
    sleeves = session.exec(select(SleeveRecord)).all() 
    return templates.TemplateResponse(
        request=request, 
        name="sleeves.html", 
        context={"sleeves": sleeves}
    )


# POST
# create sleeve
@router.post("", response_model=SleeveRecord, status_code=status.HTTP_201_CREATED)
async def create_sleeve(
    new_sleeve: Sleeve, 
    session: Session = Depends(get_session), 
):
    sleeve = SleeveRecord(**new_sleeve.model_dump())
    session.add(sleeve)
    session.commit()
    session.refresh(sleeve)
    return sleeve


# DELETE
# delete sleeve
@router.delete("/{sleeve_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_sleeve(
    sleeve_id: int, 
    session: Session = Depends(get_session), 
) -> Response: 
    sleeve = session.get(SleeveRecord, sleeve_id)
    if sleeve is None: 
        raise HTTPException(status_code=404, detail="Sleeve not found") # sleeve ID not found 

    session.delete(sleeve)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# PUT 
# update existing sleeve dict
@router.put("/{sleeve_id}", response_model=SleeveRecord)
async def update_sleeves(
    sleeve_id: int, 
    update: Sleeve, 
    session: Session = Depends(get_session), 
): 
    sleeve = session.get(SleeveRecord, sleeve_id)
    if sleeve is None: 
        raise HTTPException(status_code=404, detail="Sleeve not found") # sleeve ID not found 
    
    sleeve.cost = update.cost
    sleeve.color = update.color 
    sleeve.finish = update.finish 
    sleeve.quanity = update.quanity

    session.add(sleeve)
    session.commit()
    session.refresh(sleeve)
    return sleeve
