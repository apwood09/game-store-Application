"""create inventory tables

Revision ID: 692a46f8a0fa
Revises: 
Create Date: 2026-12-17 00:59:08.885349

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel


# revision identifiers, used by Alembic.
revision: str = '692a46f8a0fa'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_table('card',
    sa.Column('card_id', sa.Integer(), nullable=False),
    sa.Column('name', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('cost', sa.Numeric(), nullable=False),
    sa.Column('mana_cost', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('rarity', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('quanity', sa.Integer(), nullable=False),
    sa.PrimaryKeyConstraint('card_id')
    )
    op.create_table('dice',
    sa.Column('dice_id', sa.Integer(), nullable=False),
    sa.Column('cost', sa.Numeric(), nullable=False),
    sa.Column('color', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('category', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('material', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('quanity', sa.Integer(), nullable=False),
    sa.PrimaryKeyConstraint('dice_id')
    )
    op.create_table('sleeve',
    sa.Column('sleeve_id', sa.Integer(), nullable=False),
    sa.Column('cost', sa.Numeric(), nullable=False),
    sa.Column('color', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('finish', sqlmodel.sql.sqltypes.AutoString(), nullable=False),
    sa.Column('quanity', sa.Integer(), nullable=False),
    sa.PrimaryKeyConstraint('sleeve_id')
    )


def downgrade() -> None:
    """Downgrade schema."""
    
    op.drop_table('sleeve')
    op.drop_table('dice')
    op.drop_table('card')

