from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

from backend.app.api.router import api_router
from backend.app.db import init_db, get_session
from backend.app.seed import seed_data

app = FastAPI(title="Haven Huzurevi", version="0.1.0")
app.include_router(api_router)

templates = Jinja2Templates(directory="app/templates")

@app.on_event("startup")
def ob_startup() -> None:
    init_db()
    with get_session() as session:
        seed_data(session)

@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", {"request": request})