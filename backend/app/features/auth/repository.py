from app.models import Account, LoginSession
from sqlmodel import Session, select


def get_by_email(session: Session, email: str) -> Account | None:
    return session.exec(select(Account).where(Account.email == email)).first()


def revoke_token(session: Session, token_hash: str) -> None:
    login_session = session.get(LoginSession, token_hash)
    if login_session:
        session.delete(login_session)
        session.commit()
