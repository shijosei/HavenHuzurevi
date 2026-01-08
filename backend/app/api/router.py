from fastapi import APIRouter

from backend.app.api.routes import auth, branches, patients, shifts

api_router = APIRouter(prefix="/api")
api_router.include_router(auth.router)
api_router.include_router(branches.router)
api_router.include_router(patients.router)
api_router.include_router(shifts.router)
