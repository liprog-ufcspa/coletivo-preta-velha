from typing import Annotated

from app.core.security import require_permission
from app.db import get_session
from app.features.permissions import service
from app.features.permissions.schemas import PermissionGrant
from app.models import Account
from fastapi import Depends
from sqlmodel import Session


def get_matrix(
    _: Annotated[Account, Depends(require_permission("roles.permissions.read"))],
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    return service.read_matrix(session)


def update_matrix(
    payload: PermissionGrant,
    _: Annotated[Account, Depends(require_permission("roles.permissions.update"))],
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    return service.update_matrix(session, payload.roles)
