from app.features.permissions.catalog import PERMISSIONS
from app.models import Permission, RolePermission
from sqlmodel import Session, select


def read_matrix(session: Session) -> dict:
    grants = {
        role: sorted(
            session.exec(
                select(RolePermission.permission_key).where(
                    RolePermission.role_name == role
                )
            ).all()
        )
        for role in ("Professor", "Voluntário")
    }
    return {
        "roles": ["Professor", "Voluntário"],
        "permissions": [
            {"key": item.key, "label": item.label, "group": item.group}
            for item in PERMISSIONS
            if item.configurable
        ],
        "grants": grants,
    }


def replace_role_grants(session: Session, role_name: str, keys: set[str]) -> None:
    for current in session.exec(
        select(RolePermission).where(RolePermission.role_name == role_name)
    ).all():
        session.delete(current)
    for key in keys:
        session.add(RolePermission(role_name=role_name, permission_key=key))
