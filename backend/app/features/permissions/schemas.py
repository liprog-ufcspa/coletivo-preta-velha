from pydantic import BaseModel


class PermissionGrant(BaseModel):
    roles: dict[str, list[str]]
