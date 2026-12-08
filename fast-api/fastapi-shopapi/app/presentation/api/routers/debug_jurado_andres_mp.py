# app/presentation/api/routers/debug_jurado_andres_mp.py
from datetime import datetime, timezone

from fastapi import APIRouter

from app.presentation.api.schemas.user import MemberOut

router = APIRouter(tags=["debug"])


@router.get("/_debug/members-sample/", response_model=MemberOut)
def members_sample() -> MemberOut:
    return MemberOut(
        id=999,
        username="lector_demo",
        email="demo@biblioteca.test",
        card_number="LIB-000999",
        first_name="Demo",
        last_name="Biblioteca",
        is_librarian=False,
        is_active=True,
        date_joined=datetime.now(timezone.utc),
    )