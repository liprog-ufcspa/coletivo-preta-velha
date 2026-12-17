import hashlib
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import Cookie, Depends, HTTPException, status
from sqlmodel import Session, select

from app.db import get_session
from app.features.permissions.catalog import (
    COLLECTIVE_ADMIN,
    PERMISSIONS,
    SYSTEM_ADMIN,
)
from app.models import Account, LoginSession, RolePermission

password_hasher = PasswordHasher()
SESSION_COOKIE = "cpv_session"
SESSION_DAYS = 7


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return password_hasher.verify(password_hash, password)
    except VerifyMismatchError:
        return False


def token_digest(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def get_current_account(
    token: Annotated[str | None, Cookie(alias=SESSION_COOKIE)] = None,
    session: Session = Depends(get_session),
) -> Account:
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Autenticação necessária"
        )
    stored = session.get(LoginSession, token_digest(token))
    now = datetime.now(timezone.utc)
    expires_at = stored.expires_at if stored else None
    if expires_at and expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if not stored or expires_at <= now:
        if stored:
            session.delete(stored)
            session.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Sessão expirada"
        )
    account = session.get(Account, stored.account_id)
    if not account or not account.active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Conta inativa"
        )
    return account


def permission_keys(account: Account, session: Session) -> set[str]:
    if account.role_name == SYSTEM_ADMIN:
        return {permission.key for permission in PERMISSIONS}
    if account.role_name == COLLECTIVE_ADMIN:
        return {
            "accounts.read",
            "accounts.create",
            "accounts.update",
            "accounts.deactivate",
            "patients.read",
            "patients.create",
            "patients.update",
            "patients.deactivate",
        }
    return set(
        session.exec(
            select(RolePermission.permission_key).where(
                RolePermission.role_name == account.role_name
            )
        ).all()
    )


def require_permission(key: str):
    def dependency(
        account: Annotated[Account, Depends(get_current_account)],
        session: Annotated[Session, Depends(get_session)],
    ) -> Account:
        if key not in permission_keys(account, session):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Sem permissão para esta operação",
            )
        return account

    return dependency


def create_login_session(session: Session, account: Account) -> str:
    token = secrets.token_urlsafe(32)
    session.add(
        LoginSession(
            token_hash=token_digest(token),
            account_id=account.id,
            expires_at=datetime.now(timezone.utc) + timedelta(days=SESSION_DAYS),
        )
    )
    session.commit()
    return token


def cookie_options() -> dict:
    return {
        "httponly": True,
        "secure": os.getenv("COOKIE_SECURE", "false").lower() == "true",
        "samesite": "lax",
        "max_age": SESSION_DAYS * 24 * 60 * 60,
        "path": "/",
    }
