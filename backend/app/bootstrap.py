import os

from sqlmodel import Session, select

from app.core.security import hash_password
from app.db import engine
from app.features.permissions.catalog import (
    DEFAULT_GRANTS,
    PERMISSIONS,
    ROLE_NAMES,
    SYSTEM_ADMIN,
)
from app.models import Account, Permission, Role, RolePermission


def initialize_application() -> None:
    with Session(engine) as session:
        for name in ROLE_NAMES:
            if not session.get(Role, name):
                session.add(Role(name=name))
        for item in PERMISSIONS:
            if not session.get(Permission, item.key):
                session.add(
                    Permission(
                        key=item.key,
                        label=item.label,
                        group_name=item.group,
                        configurable=item.configurable,
                    )
                )
        session.commit()
        for role_name, permissions in DEFAULT_GRANTS.items():
            for key in permissions:
                if not session.get(RolePermission, (role_name, key)):
                    session.add(RolePermission(role_name=role_name, permission_key=key))
        session.commit()

        admin_email = os.getenv("ADMIN_EMAIL", "").strip().lower()
        admin_password = os.getenv("ADMIN_PASSWORD", "")
        admin_name = os.getenv("ADMIN_NAME", "Administrador geral").strip()
        existing_admin = session.exec(
            select(Account).where(Account.role_name == SYSTEM_ADMIN, Account.active)
        ).first()
        if not existing_admin:
            if not admin_email or not admin_password:
                raise RuntimeError(
                    "Configure ADMIN_EMAIL e ADMIN_PASSWORD para provisionar o primeiro Administrador do sistema"
                )
            if len(admin_password) < 10:
                raise RuntimeError(
                    "ADMIN_PASSWORD precisa ter pelo menos 10 caracteres"
                )
            if session.exec(
                select(Account).where(Account.email == admin_email)
            ).first():
                raise RuntimeError("ADMIN_EMAIL já pertence a outra conta")
            session.add(
                Account(
                    name=admin_name or "Administrador geral",
                    email=admin_email,
                    password_hash=hash_password(admin_password),
                    role_name=SYSTEM_ADMIN,
                )
            )
            session.commit()
