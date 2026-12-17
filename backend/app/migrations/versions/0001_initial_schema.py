"""Create the initial schema for accounts, RBAC and patient records.

Revision ID: 0001_initial
Revises:
"""

import sqlalchemy as sa
from alembic import op

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table("role", sa.Column("name", sa.String(), primary_key=True))
    op.bulk_insert(
        sa.table("role", sa.column("name", sa.String())),
        [
            {"name": "Administrador do sistema"},
            {"name": "Administrador do coletivo"},
            {"name": "Professor"},
            {"name": "Voluntário"},
        ],
    )
    op.create_table(
        "permission",
        sa.Column("key", sa.String(), primary_key=True),
        sa.Column("label", sa.String(), nullable=False),
        sa.Column("group_name", sa.String(), nullable=False),
        sa.Column("configurable", sa.Boolean(), nullable=False),
    )
    op.create_table(
        "rolepermission",
        sa.Column(
            "role_name", sa.String(), sa.ForeignKey("role.name"), primary_key=True
        ),
        sa.Column(
            "permission_key",
            sa.String(),
            sa.ForeignKey("permission.key"),
            primary_key=True,
        ),
    )
    op.create_table(
        "account",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("email", sa.String(), nullable=False),
        sa.Column("password_hash", sa.String(), nullable=False),
        sa.Column("role_name", sa.String(), sa.ForeignKey("role.name"), nullable=False),
        sa.Column("active", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_account_email", "account", ["email"], unique=True)
    op.create_index("ix_account_role_name", "account", ["role_name"])
    op.create_table(
        "patient",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("display_id", sa.BigInteger(), sa.Identity(), nullable=False),
        sa.Column("full_name", sa.String(), nullable=False),
        sa.Column("birth_date", sa.Date(), nullable=True),
        sa.Column("phone", sa.String(), nullable=True),
        sa.Column("notes", sa.String(), nullable=True),
        sa.Column("active", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_by", sa.Uuid(), sa.ForeignKey("account.id"), nullable=False),
        sa.Column("updated_by", sa.Uuid(), sa.ForeignKey("account.id"), nullable=False),
    )
    op.create_index("ix_patient_display_id", "patient", ["display_id"], unique=True)
    op.create_index("ix_patient_full_name", "patient", ["full_name"])
    op.create_index("ix_patient_active", "patient", ["active"])
    op.create_table(
        "loginsession",
        sa.Column("token_hash", sa.String(), primary_key=True),
        sa.Column("account_id", sa.Uuid(), sa.ForeignKey("account.id"), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_loginsession_account_id", "loginsession", ["account_id"])


def downgrade() -> None:
    op.drop_table("loginsession")
    op.drop_table("patient")
    op.drop_table("account")
    op.drop_table("rolepermission")
    op.drop_table("permission")
    op.drop_table("role")
