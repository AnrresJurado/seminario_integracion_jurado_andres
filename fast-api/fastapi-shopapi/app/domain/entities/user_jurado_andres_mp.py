# app/domain/entities/user_jurado_andres_mp.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Member:
    """Entidad de dominio del lector/usuario de biblioteca. No sabe nada de
    SQLAlchemy, Pydantic ni de dónde se sirven los archivos de media — eso es
    un detalle de infraestructura, no una regla de negocio.
    """

    id: int | None
    username: str
    email: str
    hashed_password: str
    card_number: str = ""
    first_name: str = ""
    last_name: str = ""
    is_librarian: bool = False
    is_active: bool = True
    date_joined: datetime | None = None
    avatar: str | None = None