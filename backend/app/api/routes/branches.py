from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from backend.app.api.deps import get_db_session
from backend.app.models import Branch
from backend.app.schemas import BranchRead

router = APIRouter(prefix="/branches", tags=["branches"])

@router.get("/", response_model=BranchRead)
def list_branches(session: Session = Depends(get_db_session)) -> list[BranchRead]:
    branches = session.exec(Branch).all()
    return [BranchRead(id=b.id, name=b.name, location=b.location) for b in branches]