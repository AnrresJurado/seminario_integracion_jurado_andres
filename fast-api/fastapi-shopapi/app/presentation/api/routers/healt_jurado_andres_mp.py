# app/presentation/api/routers/health.py
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health/")
def health_check() -> dict[str, str]:
    """Endpoint de salud del servicio del sistema de gestión de bibliotecas."""
    return {"status": "ok", "service": "library-management-api", "version": "1.0"}