from datetime import date
from typing import Optional

from sqlmodel import Field, SQLModel

class Branch(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    location: str

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, primary_key=True)
    password_hash: str
    role: str
    branch_id: int = Field(foreign_key="branch.id")

class Patient(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    age: str
    diagnosis: str
    current_problem: str
    gender: str
    branch_id: int = Field(foreign_key="branch.id")

class PatientDiet(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="patient.id")
    diet_plan: str
    notes: str

class Medication(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="patient.id")
    pill_name: str
    dosage: str
    schedule: str

class Shift(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    shift_date: date
    shift_type: str
    is_holiday: bool = False
    note: str= ""