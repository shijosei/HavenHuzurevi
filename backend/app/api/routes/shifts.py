from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from backend.app.api.deps import get_current_user, get_db_session
from backend.app.models import Shift, User
from backend.app.schemas import ShiftRead

router = APIRouter(prefix="/shifts", tags=["shifts"])

@router.get("/me", response_model=list[ShiftRead])
def my_shifts(
        session: Session = Depends(get_db_session),
        current_user: User = Depends(get_current_user),
) -> list[ShiftRead]:
    shifts = session.exec(select(Shift).where(Shift.user_id == current_user.id)).all()
    return (
        ShiftRead(
            shift_data=shift.shift_data,
            shift_type=shift.shift_type,
            is_holiday=shift.is_holiday,
            note=shift.note,
        )
        for shift in shifts
    )