from uuid import UUID

from app.models import Patient
from sqlmodel import Session, select


def list_patients(
    session: Session, search: str | None, active: bool | None
) -> list[Patient]:
    query = select(Patient)
    if active is not None:
        query = query.where(Patient.active == active)
    if search:
        if search.isdigit():
            query = query.where(Patient.display_id == int(search))
        else:
            query = query.where(Patient.full_name.ilike(f"%{search}%"))
    return list(session.exec(query.order_by(Patient.full_name).limit(200)).all())


def get_patient(session: Session, patient_id: UUID) -> Patient | None:
    return session.get(Patient, patient_id)


def save_patient(session: Session, patient: Patient) -> Patient:
    session.add(patient)
    session.commit()
    session.refresh(patient)
    return patient
