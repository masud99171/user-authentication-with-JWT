"""phone number column adding for our users table

Revision ID: 264b95819d64
Revises: 
Create Date: 2026-12-20 22:36:38.796404

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '264b95819d64'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("users" , sa.Column("phone", sa.String(20) ,nullable = True))
    


# def downgrade() -> None:
#     op.drop_column('user','phone' )
def downgrade() -> None:
    op.drop_column("users", "phone")
