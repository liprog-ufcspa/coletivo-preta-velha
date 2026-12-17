from datetime import date
from uuid import UUID

from app.features.patients import repository
from app.features.patients.schemas import PatientCreate, PatientUpdate
from app.models import Account, Patient, utc_now
from fastapi import HTTPException
from sqlmodel import Session


def list_patients(
    session: Session, search: str | None, active: bool | None
) -> list[Patient]:
    return repository.list_patients(session, search, active)


def get_patient(session: Session, patient_id: UUID) -> Patient:
    patient = repository.get_patient(session, patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Paciente não encontrado")
    return patient


def create_patient(session: Session, actor: Account, data: PatientCreate) -> Patient:
    if data.birth_date and data.birth_date > date.today():
        raise HTTPException(
            status_code=422, detail="A data de nascimento não pode estar no futuro"
        )
    return repository.save_patient(
        session,
        Patient(
            full_name=data.full_name.strip(),
            birth_date=data.birth_date,
            phone=data.phone.strip() if data.phone else None,
            notes=data.notes.strip() if data.notes else None,
            created_by=actor.id,
            updated_by=actor.id,
        ),
    )


def update_patient(
    session: Session, actor: Account, patient_id: UUID, data: PatientUpdate
) -> Patient:
    patient = get_patient(session, patient_id)
    changes = data.model_dump(exclude_unset=True)
    if changes.get("birth_date") and changes["birth_date"] > date.today():
        raise HTTPException(
            status_code=422, detail="A data de nascimento não pode estar no futuro"
        )
    for key, value in changes.items():
        setattr(patient, key, value.strip() if isinstance(value, str) else value)
    patient.updated_at = utc_now()
    patient.updated_by = actor.id
    return repository.save_patient(session, patient)


def set_patient_active(
    session: Session, actor: Account, patient_id: UUID, active: bool
) -> Patient:
    patient = get_patient(session, patient_id)
    patient.active = active
    patient.updated_at = utc_now()
    patient.updated_by = actor.id
    return repository.save_patient(session, patient)
