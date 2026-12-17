from datetime import date, datetime, timezone
from uuid import UUID, uuid4

from sqlalchemy import BigInteger, Column, Identity
from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Role(SQLModel, table=True):
    name: str = Field(primary_key=True)


class Permission(SQLModel, table=True):
    key: str = Field(primary_key=True)
    label: str
    group_name: str
    configurable: bool = True


class RolePermission(SQLModel, table=True):
    role_name: str = Field(foreign_key="role.name", primary_key=True)
    permission_key: str = Field(foreign_key="permission.key", primary_key=True)


class Account(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    email: str = Field(index=True, unique=True)
    password_hash: str
    role_name: str = Field(foreign_key="role.name", index=True)
    active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)


class Patient(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    display_id: int | None = Field(
        default=None,
        sa_column=Column(
            BigInteger, Identity(), unique=True, index=True, nullable=False
        ),
    )
    full_name: str = Field(index=True)
    birth_date: date | None = None
    phone: str | None = None
    notes: str | None = None
    active: bool = Field(default=True, index=True)
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)
    created_by: UUID = Field(foreign_key="account.id")
    updated_by: UUID = Field(foreign_key="account.id")


class LoginSession(SQLModel, table=True):
    token_hash: str = Field(primary_key=True)
    account_id: UUID = Field(foreign_key="account.id", index=True)
    expires_at: datetime
