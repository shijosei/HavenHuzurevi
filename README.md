# Haven-Huzurevi

A starter backend for a nursery house(huzurevi) management app. 
The API supports branches, role-based access to patient information, and worker shifts.

## Quick Start

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

Open `http://localhost:8000/docs` for API documentation.

## Demo users

All demo users use the password `password123`.

| Role  | Username      | Branch   |
|-------|---------------|----------|
| Nurse | nurse.mücahit | Yeşilköy |
| Chef  | chef.mürvet   | Yeşilköy |
| Doctor| doctor.deniz  | Florya   |

## API overview

- `GET /api/branches` - list available branches
- `POST /api/auth/login` - login (OAuth2 password form)
- `GET /api/patients` - list patients for your branch (role-based fields)
- `GET /api/patients/{id}` - patient detail (role-based fields)
- `GET /api/shifts/me` - view your shifts/holidays

## Next steps

- Build a web UI that consumes the API.
- Add CRUD endpoints for patients, medications, and schedules.
- Add a mobile client once the web UI is stable.