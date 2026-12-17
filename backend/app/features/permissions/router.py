from typing import Annotated

from app.core.security import require_permission
from app.db import get_session
from app.features.permissions import controller
from app.features.permissions.schemas import PermissionGrant
from app.models import Account
from fastapi import APIRouter, Depends
from sqlmodel import Session

router = APIRouter(prefix="/permissions", tags=["permissions"])


@router.get("")
def get_matrix(
    actor: Annotated[Account, Depends(require_permission("roles.permissions.read"))],
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    return controller.get_matrix(actor, session)


@router.put("")
def update_matrix(
    payload: PermissionGrant,
    actor: Annotated[Account, Depends(require_permission("roles.permissions.update"))],
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    return controller.update_matrix(payload, actor, session)
