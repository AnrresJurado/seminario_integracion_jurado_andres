# app/domain/entities/order_jurado_andres_mp.py
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from decimal import Decimal

from app.domain.entities.product_jurado_andres_mp import Book
from app.domain.entities.user_jurado_andres_mp import Member

LOAN_STATUS_CHOICES = ["reserved", "active", "returned", "overdue", "cancelled"]
DEFAULT_FINE_PER_DAY = Decimal("1.50")


@dataclass
class LoanItem:
    id: int | None
    loan_id: int | None
    book_id: int
    quantity: int
    daily_fine_rate: Decimal
    book: Book | None = None

    @property
    def subtotal_fine(self, overdue_days: int = 0) -> float:
        if overdue_days <= 0:
            return 0.0
        return float(self.daily_fine_rate * overdue_days * self.quantity)


@dataclass
class Loan:
    id: int | None
    member_id: int
    status: str = "reserved"
    due_date: datetime | None = None
    total_fine: Decimal = Decimal("0")
    created_at: datetime | None = None
    updated_at: datetime | None = None
    member: Member | None = None
    items: list[LoanItem] = field(default_factory=list)

    @property
    def num_items(self) -> int:
        return sum(item.quantity for item in self.items)

    def set_default_due_date(self, days: int = 14) -> None:
        base = self.created_at or datetime.utcnow()
        self.due_date = base + timedelta(days=days)

    def recalculate_fine(self, overdue_days: int = 0) -> None:
        """Regla de negocio: la multa total SIEMPRE se deriva de los ítems prestados
        y los días de retraso, nunca de un valor enviado por el cliente."""
        if overdue_days <= 0:
            self.total_fine = Decimal("0")
            return
        self.total_fine = sum(
            (item.daily_fine_rate * item.quantity * overdue_days for item in self.items),
            Decimal("0"),
        )

    def find_item_by_book(self, book_id: int) -> LoanItem | None:
        return next((item for item in self.items if item.book_id == book_id), None)