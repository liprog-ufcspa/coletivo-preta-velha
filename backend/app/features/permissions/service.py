from app.features.permissions import repository
from app.features.permissions.catalog import CONFIGURABLE_KEYS
from fastapi import HTTPException
from sqlmodel import Session


def read_matrix(session: Session) -> dict:
    return repository.read_matrix(session)


def update_matrix(session: Session, roles: dict[str, list[str]]) -> dict:
    if set(roles) != {"Professor", "Voluntário"}:
        raise HTTPException(
            status_code=422, detail="A matriz aceita somente Professor e Voluntário"
        )
    for role, permissions in roles.items():
        if not set(permissions).issubset(CONFIGURABLE_KEYS):
            raise HTTPException(
                status_code=422,
                detail="Uma ou mais permissões são reservadas ao Administrador do sistema",
            )
    try:
        for role, permissions in roles.items():
            repository.replace_role_grants(session, role, set(permissions))
        session.commit()
    except Exception:
        session.rollback()
        raise
    return repository.read_matrix(session)
