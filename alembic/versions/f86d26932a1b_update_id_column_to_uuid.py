"""update ID column to UUID

Revision ID: f86d26932a1b
Revises: 0c087bf3609f
Create Date: 2026-12-13 02:50:38.664831

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'f86d26932a1b'
down_revision: str | Sequence[str] | None = '0c087bf3609f'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    # SQLite/D1 cannot ALTER COLUMN ... TYPE, so use batch mode, which
    # recreates the table with the new column type and copies rows across.
    with op.batch_alter_table('flags') as batch_op:
        batch_op.alter_column('id',
                   existing_type=sa.INTEGER(),
                   type_=sa.Uuid(),
                   existing_nullable=False)


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('flags') as batch_op:
        batch_op.alter_column('id',
                   existing_type=sa.Uuid(),
                   type_=sa.INTEGER(),
                   existing_nullable=False)
