from typing import Annotated
from uuid import UUID

from app.core.security import require_permission
from app.db import get_session
from app.features.accounts import service
from app.features.accounts.schemas import AccountCreate, AccountRead, AccountUpdate
from app.models import Account
from fastapi import Depends
from sqlmodel import Session


def list_accounts(
    actor: Annotated[Account, Depends(require_permission("accounts.read"))],
    session: Annotated[Session, Depends(get_session)],
) -> list[AccountRead]:
    return [
        AccountRead.model_validate(account)
        for account in service.list_accounts(session, actor)
    ]


def create_account(
    payload: AccountCreate,
    actor: Annotated[Account, Depends(require_permission("accounts.create"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return service.create_account(session, actor, payload)


def update_account(
    account_id: UUID,
    payload: AccountUpdate,
    actor: Annotated[Account, Depends(require_permission("accounts.update"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return service.update_account(session, actor, account_id, payload)


def deactivate_account(
    account_id: UUID,
    actor: Annotated[Account, Depends(require_permission("accounts.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return service.set_account_active(session, actor, account_id, False)


def reactivate_account(
    account_id: UUID,
    actor: Annotated[Account, Depends(require_permission("accounts.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return service.set_account_active(session, actor, account_id, True)
