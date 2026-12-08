# app/presentation/api/routers/debug.py
from datetime import datetime, timezone

from fastapi import APIRouter

from app.presentation.api.schemas.book import BookOut

router = APIRouter(tags=["debug"])


@router.get("/_debug/books-sample/", response_model=BookOut)
def books_sample() -> BookOut:
    return BookOut(
        id=999,
        isbn="978-0-13-235088-4",
        title="Clean Code",
        author="Robert C. Martin",
        category="Software Engineering",
        published_year=2008,
        total_copies=5,
        available_copies=3,
        is_available=True,
        created_at=datetime.now(timezone.utc),
    )