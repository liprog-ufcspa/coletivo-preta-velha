from typing import Annotated
from uuid import UUID

from app.core.security import require_permission
from app.db import get_session
from app.features.patients import controller
from app.features.patients.schemas import PatientCreate, PatientRead, PatientUpdate
from app.models import Account
from fastapi import APIRouter, Depends, Query, status
from sqlmodel import Session

router = APIRouter(prefix="/patients", tags=["patients"])


@router.get("", response_model=list[PatientRead])
def list_patients(
    actor: Annotated[Account, Depends(require_permission("patients.read"))],
    session: Annotated[Session, Depends(get_session)],
    search: Annotated[str | None, Query(max_length=120)] = None,
    active: Annotated[str, Query(pattern="^(true|false|all)$")] = "true",
) -> list[PatientRead]:
    return controller.list_patients(actor, session, search, active)


@router.post("", response_model=PatientRead, status_code=status.HTTP_201_CREATED)
def create_patient(
    payload: PatientCreate,
    actor: Annotated[Account, Depends(require_permission("patients.create"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return controller.create_patient(payload, actor, session)


@router.patch("/{patient_id}", response_model=PatientRead)
def update_patient(
    patient_id: UUID,
    payload: PatientUpdate,
    actor: Annotated[Account, Depends(require_permission("patients.update"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return controller.update_patient(patient_id, payload, actor, session)


@router.post("/{patient_id}/deactivate", response_model=PatientRead)
def deactivate_patient(
    patient_id: UUID,
    actor: Annotated[Account, Depends(require_permission("patients.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return controller.deactivate_patient(patient_id, actor, session)


@router.post("/{patient_id}/reactivate", response_model=PatientRead)
def reactivate_patient(
    patient_id: UUID,
    actor: Annotated[Account, Depends(require_permission("patients.deactivate"))],
    session: Annotated[Session, Depends(get_session)],
) -> PatientRead:
    return controller.reactivate_patient(patient_id, actor, session)
