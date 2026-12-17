from typing import Annotated
from uuid import UUID

from app.core.security import require_permission
from app.db import get_session
from app.features.accounts import controller
from app.features.accounts.schemas import AccountCreate, AccountRead, AccountUpdate
from app.models import Account
from fastapi import APIRouter, Depends, status
from sqlmodel import Session

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.get("", response_model=list[AccountRead])
def list_accounts(
    actor: Annotated[Account, Depends(require_permission("accounts.read"))],
    session: Annotated[Session, Depends(get_session)],
) -> list[AccountRead]:
    return controller.list_accounts(actor, session)


@router.post("", response_model=AccountRead, status_code=status.HTTP_201_CREATED)
def create_account(
    payload: AccountCreate,
    actor: Annotated[Account, Depends(require_permission("accounts.create"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return controller.create_account(payload, actor, session)


@router.patch("/{account_id}", response_model=AccountRead)
def update_account(
    account_id: UUID,
    payload: AccountUpdate,
    actor: Annotated[Account, Depends(require_permission("accounts.update"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return controller.update_account(account_id, payload, actor, session)


@router.post("/{account_id}/deactivate", response_model=AccountRead)
def deactivate_account(
    account_id: UUID,
    actor: Annotated[Account, Depends(require_permission("accounts.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return controller.deactivate_account(account_id, actor, session)


@router.post("/{account_id}/reactivate", response_model=AccountRead)
def reactivate_account(
    account_id: UUID,
    actor: Annotated[Account, Depends(require_permission("accounts.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> AccountRead:
    return controller.reactivate_account(account_id, actor, session)
