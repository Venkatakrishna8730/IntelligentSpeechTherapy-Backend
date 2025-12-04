"""rename user table to users

Revision ID: 772e9dfc0cd7
Revises: 64d58337f89a
Create Date: 2025-12-04 20:32:27.260629

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '772e9dfc0cd7'
down_revision = '64d58337f89a'
branch_labels = None
depends_on = None

def upgrade():
    op.rename_table('user', 'users')

def downgrade():
    op.rename_table('users', 'user')
