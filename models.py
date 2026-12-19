from decimal import Decimal

from sqlmodel import Field, SQLModel


class DieRecord(SQLModel, table=True):
    dice_id: int | None = Field(default=None, primary_key=True)
    cost: Decimal
    color: str
    category: str
    material: str
    quanity: int
