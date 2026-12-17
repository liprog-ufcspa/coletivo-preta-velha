from uuid import UUID

from app.models import Account, LoginSession
from sqlmodel import Session, select


def list_accounts(session: Session) -> list[Account]:
    return list(session.exec(select(Account).order_by(Account.name)).all())


def get_account(session: Session, account_id: UUID) -> Account | None:
    return session.get(Account, account_id)


def get_by_email(session: Session, email: str) -> Account | None:
    return session.exec(select(Account).where(Account.email == email)).first()


def email_in_use(session: Session, email: str, except_id: UUID | None = None) -> bool:
    query = select(Account).where(Account.email == email)
    if except_id is not None:
        query = query.where(Account.id != except_id)
    return session.exec(query).first() is not None


def save_account(session: Session, account: Account) -> Account:
    session.add(account)
    session.commit()
    session.refresh(account)
    return account


def revoke_sessions(session: Session, account_id: UUID) -> None:
    for login_session in session.exec(
        select(LoginSession).where(LoginSession.account_id == account_id)
    ).all():
        session.delete(login_session)
