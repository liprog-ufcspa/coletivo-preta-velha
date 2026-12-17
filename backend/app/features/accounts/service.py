from datetime import UTC, datetime
from uuid import UUID

from app.core.security import hash_password
from app.features.accounts import repository
from app.features.accounts.schemas import AccountCreate, AccountUpdate
from app.features.permissions.catalog import (
    COLLECTIVE_ADMIN,
    MANAGED_ROLES,
    ROLE_NAMES,
    SYSTEM_ADMIN,
)
from app.models import Account, utc_now
from fastapi import HTTPException
from sqlmodel import Session, select


def normalize_email(email: str) -> str:
    normalized = email.strip().lower()
    if "@" not in normalized or normalized.startswith("@") or normalized.endswith("@"):
        raise HTTPException(status_code=422, detail="Informe um e-mail válido")
    return normalized


def _roles_manageable_by(actor: Account) -> set[str]:
    if actor.role_name == SYSTEM_ADMIN:
        return set(ROLE_NAMES)
    if actor.role_name == COLLECTIVE_ADMIN:
        return set(MANAGED_ROLES)
    return set()


def _get_manageable_account(
    session: Session, actor: Account, account_id: UUID
) -> Account:
    account = repository.get_account(session, account_id)
    if not account or account.role_name not in _roles_manageable_by(actor):
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    return account


def _ensure_another_system_admin(session: Session) -> None:
    active_admins = session.exec(
        select(Account)
        .where(Account.role_name == SYSTEM_ADMIN, Account.active)
        .order_by(Account.id)
        .with_for_update()
    ).all()
    if len(active_admins) <= 1:
        raise HTTPException(
            status_code=409,
            detail="É necessário manter pelo menos um Administrador do sistema ativo",
        )


def list_accounts(session: Session, actor: Account) -> list[Account]:
    accounts = repository.list_accounts(session)
    visible_roles = _roles_manageable_by(actor)
    return [account for account in accounts if account.role_name in visible_roles]


def create_account(session: Session, actor: Account, data: AccountCreate) -> Account:
    if data.role_name not in _roles_manageable_by(actor):
        raise HTTPException(
            status_code=403, detail="Você não pode criar uma conta com esse papel"
        )
    email = normalize_email(data.email)
    if repository.email_in_use(session, email):
        raise HTTPException(
            status_code=409, detail="Já existe uma conta com este e-mail"
        )
    return repository.save_account(
        session,
        Account(
            name=data.name.strip(),
            email=email,
            role_name=data.role_name,
            password_hash=hash_password(data.password),
        ),
    )


def update_account(
    session: Session, actor: Account, account_id: UUID, data: AccountUpdate
) -> Account:
    account = _get_manageable_account(session, actor, account_id)
    changes = data.model_dump(exclude_unset=True)
    if changes.get("role_name") is not None:
        if changes["role_name"] not in _roles_manageable_by(actor):
            raise HTTPException(
                status_code=403, detail="Você não pode atribuir esse papel"
            )
        if (
            account.active
            and account.role_name == SYSTEM_ADMIN
            and changes["role_name"] != SYSTEM_ADMIN
        ):
            _ensure_another_system_admin(session)
            if actor.id == account.id:
                raise HTTPException(
                    status_code=409,
                    detail="Transfira a administração antes de alterar seu próprio papel",
                )
    if changes.get("email") is not None:
        changes["email"] = normalize_email(changes["email"])
        if repository.email_in_use(session, changes["email"], account.id):
            raise HTTPException(
                status_code=409, detail="Já existe uma conta com este e-mail"
            )
    password = changes.pop("password", None)
    if password:
        account.password_hash = hash_password(password)
    for key, value in changes.items():
        if value is not None:
            setattr(account, key, value.strip() if isinstance(value, str) else value)
    account.updated_at = utc_now()
    return repository.save_account(session, account)


def set_account_active(
    session: Session, actor: Account, account_id: UUID, active: bool
) -> Account:
    account = _get_manageable_account(session, actor, account_id)
    if actor.id == account.id and not active:
        raise HTTPException(
            status_code=409, detail="Não é possível inativar a própria conta"
        )
    if not active and account.active and account.role_name == SYSTEM_ADMIN:
        _ensure_another_system_admin(session)
    account.active = active
    account.updated_at = datetime.now(UTC)
    if not active:
        repository.revoke_sessions(session, account.id)
    return repository.save_account(session, account)
