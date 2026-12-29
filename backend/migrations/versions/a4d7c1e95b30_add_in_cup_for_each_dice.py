"""add in_cup for each dice

Revision ID: a4d7c1e95b30
Revises: aa0c5c15a8a9
Create Date: 2026-12-29 16:10:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'a4d7c1e95b30'
down_revision = 'aa0c5c15a8a9'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('user', sa.Column('dice1_in_cup', sa.Boolean(), nullable=True))
    op.add_column('user', sa.Column('dice2_in_cup', sa.Boolean(), nullable=True))
    op.add_column('user', sa.Column('dice3_in_cup', sa.Boolean(), nullable=True))


def downgrade():
    op.drop_column('user', 'dice3_in_cup')
    op.drop_column('user', 'dice2_in_cup')
    op.drop_column('user', 'dice1_in_cup')
