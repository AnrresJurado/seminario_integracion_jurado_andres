# app/domain/entities/product_jurado_andres_mp.py
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.entities.category_jurado_andres_mp import Category

LATE_FEE_MULTIPLIER = Decimal("1.15")


@dataclass
class Book:
    id: int | None
    title: str
    isbn: str
    author: str
    replacement_fee: Decimal
    category_id: int
    description: str = ""
    available_copies: int = 0
    is_active: bool = True
    cover_image: str | None = None
    category: Category | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @property
    def fee_with_processing(self) -> float:
        """Regla de negocio: recargo administrativo del 15 % sobre el costo de reposición."""
        return float(round(self.replacement_fee * LATE_FEE_MULTIPLIER, 2))

    @property
    def is_available(self) -> bool:
        return self.is_active and self.available_copies > 0