from typing import Annotated

from app.core.security import get_current_account
from app.db import get_session
from app.features.auth import controller
from app.features.auth.schemas import LoginInput
from app.models import Account
from fastapi import APIRouter, Depends, Request, Response, status
from sqlmodel import Session

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/login", status_code=status.HTTP_200_OK)
def login(
    payload: LoginInput,
    response: Response,
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    return controller.login(payload, response, session)


@router.get("/me")
def current_user(
    account: Annotated[Account, Depends(get_current_account)],
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    return controller.current_user(account, session)


@router.post("/logout")
def logout(
    request: Request,
    response: Response,
    session: Annotated[Session, Depends(get_session)],
) -> dict[str, str]:
    return controller.logout(request, response, session)
