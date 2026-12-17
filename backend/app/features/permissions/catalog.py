from dataclasses import dataclass


@dataclass(frozen=True)
class PermissionDefinition:
    key: str
    label: str
    group: str
    configurable: bool = True


PERMISSIONS = (
    PermissionDefinition("patients.read", "Consultar pacientes", "Pacientes"),
    PermissionDefinition("patients.create", "Cadastrar pacientes", "Pacientes"),
    PermissionDefinition("patients.update", "Editar pacientes", "Pacientes"),
    PermissionDefinition(
        "patients.deactivate", "Inativar e reativar pacientes", "Pacientes"
    ),
    PermissionDefinition("accounts.read", "Consultar contas", "Contas", False),
    PermissionDefinition("accounts.create", "Criar contas", "Contas", False),
    PermissionDefinition("accounts.update", "Editar contas", "Contas", False),
    PermissionDefinition("accounts.deactivate", "Inativar contas", "Contas", False),
    PermissionDefinition(
        "roles.permissions.read", "Consultar permissões", "Permissões", False
    ),
    PermissionDefinition(
        "roles.permissions.update", "Alterar permissões", "Permissões", False
    ),
)

DEFAULT_GRANTS = {
    "Professor": {"patients.read"},
    "Voluntário": {"patients.read", "patients.create", "patients.update"},
}
CONFIGURABLE_KEYS = {
    permission.key for permission in PERMISSIONS if permission.configurable
}
SYSTEM_ADMIN = "Administrador do sistema"
COLLECTIVE_ADMIN = "Administrador do coletivo"
MANAGED_ROLES = ("Professor", "Voluntário")
ADMIN_ROLES = (SYSTEM_ADMIN, COLLECTIVE_ADMIN)
ROLE_NAMES = (*ADMIN_ROLES, *MANAGED_ROLES)
