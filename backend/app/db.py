from sqlmodel import Session, SQLModel, create_engine

from backend.app.core.config import settings

engine = create_engine(settings.sqlite_path, echo=False)

def init_db() -> None:
    SQLModel.metadata.create_all(engine)

def get_session() -> Session:
    return Session(engine)