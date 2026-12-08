# app/presentation/api/routers/health_jurado_andres_mp.py
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health/")
def health_check() -> dict[str, str]:
    """Endpoint de salud del servicio de gestión de bibliotecas."""
    return {"status": "ok", "version": "1.0"}
