from app.core.security import (
    create_login_session,
    permission_keys,
    token_digest,
    verify_password,
)
from app.features.auth import repository
from app.models import Account
from fastapi import HTTPException
from sqlmodel import Session


def authenticate(session: Session, email: str, password: str) -> tuple[Account, str]:
    account = repository.get_by_email(session, email.strip().lower())
    if (
        not account
        or not account.active
        or not verify_password(password, account.password_hash)
    ):
        raise HTTPException(status_code=401, detail="E-mail ou senha incorretos")
    return account, create_login_session(session, account)


def public_account(account: Account, session: Session) -> dict:
    return {
        "id": account.id,
        "name": account.name,
        "email": account.email,
        "role_name": account.role_name,
        "active": account.active,
        "permissions": sorted(permission_keys(account, session)),
    }


def logout(session: Session, token: str | None) -> None:
    if token:
        repository.revoke_token(session, token_digest(token))
