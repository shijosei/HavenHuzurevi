from datetime import date
from typing import List

from pydantic import BaseModel

class BranchRead(BaseModel):
    id: str
    name: str
    location: str

class Token(BaseModel):
    access_token: str
    token_type: str= 'bearer'

class PatientRead(BaseModel):
    id: int
    name: str
    age: int
    diagnosis: str | None = None
    current_problem : str | None = None

class PatientDetail(PatientRead):
    diet_plan: str | None = None
    diet_notes: str | None = None
    medication: List[str] = []

class ShiftRead(BaseModel):
    shift_date: date
    shift_type: str
    is_holiday: bool
    note: str