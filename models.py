from decimal import Decimal
from sqlmodel import Field, SQLModel

# MODELS
# Card
class Card(SQLModel, table=True): 
    card_id: int | None = Field(default=None, primary_key=True)
    name: str
    cost: Decimal
    mana_cost: str
    rarity: str
    quanity: int 

# Dice
class Dice(SQLModel, table=True): 
    dice_id: int | None = Field(default=None, primary_key=True)
    cost: Decimal
    color: str
    category: str
    material: str
    quanity: int 

# Sleeve 
class Sleeve(SQLModel, table=True): 
    sleeve_id: int | None = Field(default=None, primary_key=True)
    cost: Decimal
    color: str
    finish: str 
    quanity: int 
