from typing import Annotated
from uuid import UUID

from app.core.security import require_permission
from app.db import get_session
from app.features.patients import service
from app.features.patients.schemas import PatientCreate, PatientRead, PatientUpdate
from app.models import Account
from fastapi import Depends, Query
from sqlmodel import Session


def list_patients(
    _: Annotated[Account, Depends(require_permission("patients.read"))],
    session: Annotated[Session, Depends(get_session)],
    search: Annotated[str | None, Query(max_length=120)] = None,
    active: Annotated[str, Query(pattern="^(true|false|all)$")] = "true",
) -> list[PatientRead]:
    active_filter = None if active == "all" else active == "true"
    patients = service.list_patients(
        session, search.strip() if search else None, active_filter
    )
    return [PatientRead.model_validate(patient) for patient in patients]


def create_patient(
    payload: PatientCreate,
    actor: Annotated[Account, Depends(require_permission("patients.create"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return service.create_patient(session, actor, payload)


def update_patient(
    patient_id: UUID,
    payload: PatientUpdate,
    actor: Annotated[Account, Depends(require_permission("patients.update"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return service.update_patient(session, actor, patient_id, payload)


def deactivate_patient(
    patient_id: UUID,
    actor: Annotated[Account, Depends(require_permission("patients.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return service.set_patient_active(session, actor, patient_id, False)


def reactivate_patient(
    patient_id: UUID,
    actor: Annotated[Account, Depends(require_permission("patients.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return service.set_patient_active(session, actor, patient_id, True)
