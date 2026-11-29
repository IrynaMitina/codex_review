"""Add shared link expiration.

Revision ID: c7b8715e4a52
Revises: 9b7e3d41a2c0
"""

import sqlalchemy as sa
from alembic import op


revision = "c7b8715e4a52"
down_revision = "9b7e3d41a2c0"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "shared_links",
        sa.Column("expires_in_seconds", sa.Integer(), server_default="60", nullable=False),
    )


def downgrade() -> None:
    with op.batch_alter_table("shared_links") as batch_op:
        batch_op.drop_column("expires_in_seconds")
