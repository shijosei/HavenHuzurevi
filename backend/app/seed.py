from datetime import date

from sqlalchemy.sql.functions import user
from sqlmodel import Session, select

from backend.app.core.security import hash_password
from backend.app.models import Branch, Medication, Patient, PatientDiet, Shift, User

def seed_data(session: Session) -> None:
    if session.exec(select(Branch)).first():
        return

    yesilköy = Branch(name="Yeşilköy", location="İstanbul")
    florya = Branch(name="Florya", location="İstanbul")
    session.add(yesilköy)
    session.add(florya)
    session.commit()

    users = [
        User(
            username="nurse.mücahit",
            password_hash=hash_password("password123"),
            role="nurse",
            branch_id=yesilköy.id,
        ),
        User(
            username="chef.mürvet",
            password_hash=hash_password("password123"),
            role="chef",
            branch_id=yesilköy.id,
        ),
        User(
            username="doctor.deniz",
            password_hash=hash_password("password123"),
            role="doctor",
            branch_id=florya.id,
        )
    ]
    session.add_all(users)
    session.commit()

    patient = Patient(
        name="Ayten Abdullayeva",
        age=80,
        diagnosis="Dementia",
        gender="girl",
        current_problem="Sleep disruption",
        branch_id=yesilköy.id,
    )
    session.add(patient)
    session.commit()

    diet = PatientDiet(
        patient_id=patient.id,
        diet_plan="Low-salt diet with soft foods",
        notes="Encourage hydration throughout the day",
    )
    meds = [
        Medication(
            patient_id=patient.id,
            pill_name="Melatonin",
            dosage="3mg",
            schedule="Night",
        ),
        Medication(
            patient_id=patient.id,
            pill_name="Donopezil",
            dosage="5mg",
            schedule="Morning",
        ),
    ]
    session.add(diet)
    session.add_all(meds)
    session.commit()

    shifts = [
        Shift(
            user_id=user[0].id,
            shift_date=date(2026,1,14),
            shift_type="day",
            is_holiday=False,
            note="Weekly rounds",
        ),
        Shift(
            user_id=user[1].id,
            shift_date=date(2026,1,15),
            shift_type="night",
            is_holiday=False,
            note="Night shift",
        ),
        Shift(
            user_id=user[2].id,
            shift_date=date(2026,1,16),
            shift_type="day",
            is_holiday=True,
            note="Republic Day holiday",
        ),
    ]
    session.add_all(shifts)
    session.commit()