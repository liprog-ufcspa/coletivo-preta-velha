from typing import Annotated

from app.core.security import SESSION_COOKIE, cookie_options, get_current_account
from app.db import get_session
from app.features.auth import service
from app.features.auth.schemas import LoginInput
from app.models import Account
from fastapi import Depends, Request, Response
from sqlmodel import Session


def login(
    payload: LoginInput,
    response: Response,
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    account, token = service.authenticate(session, payload.email, payload.password)
    response.set_cookie(SESSION_COOKIE, token, **cookie_options())
    return {"account": service.public_account(account, session)}


def current_user(
    account: Annotated[Account, Depends(get_current_account)],
    session: Annotated[Session, Depends(get_session)],
) -> dict:
    return {"account": service.public_account(account, session)}


def logout(
    request: Request,
    response: Response,
    session: Annotated[Session, Depends(get_session)],
) -> dict[str, str]:
    service.logout(session, request.cookies.get(SESSION_COOKIE))
    response.delete_cookie(SESSION_COOKIE, path="/", httponly=True, samesite="lax")
    return {"status": "ok"}
