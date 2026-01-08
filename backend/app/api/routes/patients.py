from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from backend.app.api.deps import get_current_user, get_db_session
from backend.app.models import Medication, Patient, PatientDiet, User
from backend.app.schemas import PatientDetail, PatientRead

router = APIRouter(prefix="/patients", tags=["patients"])

ROLE_FIELDS = {
    "nurse": {"diagnosis": True, "current_problem": True, "diet": True, "meds": True},
    "doctor": {"diagnosis": True, "current_problem": True, "diet": True, "meds": True},
    "chef": {"diagnosis": False, "current_problem": False, "diet": True, "meds": False},
    "cleaner": {"diagnosis": False, "current_problem": False, "diet": False, "meds": False},
}

def role_can(user: User, field: str) -> bool:
    return ROLE_FIELDS.get(user.role, {}).get(field, False)

@router.get("/", response_model=list[PatientRead])
def list_patients(
        session: Session = Depends(get_db_session),
        current_user: User = Depends(get_current_user),
) -> list[PatientRead]:
    patients = session.exec(
        select(Patient).where(Patient.branch_id == current_user.branch_id)
    ).all()
    response = []
    for patient in patients:
        response.append(
            PatientRead(
                id=patient.id,
                name=patient.name,
                age=patient.age,
                diagnosis=patient.diagnosis if role_can(current_user, "diagnosis") else None,
                current_problem=(
                    patient.current_problem
                    if role_can(current_user, "current_problem")
                    else None
                )
            )
        )
    return response

@router.get("/{patient_id}", response_model=PatientDetail)
def get_patient(
        patient_id: int,
        session: Session = Depends(get_db_session),
        current_user: User = Depends(get_current_user),
) -> PatientDetail:
    patient = session.get(Patient, patient_id)
    if not patient or patient.branch_id != current_user.branch_id:
        raise HTTPException(status_code=404, detail="Patient not found")

    diet = session.exec(
        select(PatientDiet).where(PatientDiet.patient_id == patient_id)
    ).first()
    meds = session.exec(
        select(Medication).where(Medication.medication_id == patient_id)
    ).all()

    medication = []
    if role_can(current_user, "meds"):
        medication = [
            f"{med.pill_name} ({med.dosage}) - {med.schedule}" for med in meds
        ]

    return PatientDetail(
        id=patient_id,
        name=patient.name,
        age=patient.age,
        diagnosis=patient.diagnosis if role_can(current_user, "diagnosis") else None,
        current_problem=(
            patient.current_problem
            if role_can(current_user, "current_problem")
            else None
        ),
        diet_plan=diet.diet_plan if role_can(current_user, "diet") else None,
        diet_notes=diet.notes if role_can(current_user, "diet") else None,
        medication=medication,
    )