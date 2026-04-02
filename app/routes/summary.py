from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.services.summary_service import (
    get_financial_summary,
    get_category_breakdown,
    get_monthly_trends,
)

router = APIRouter()


@router.get("/summary")
def summary(
    month: int | None = Query(default=None),
    year: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_financial_summary(db, month=month, year=year)


@router.get("/summary/category-breakdown")
def category_breakdown(
    type: str = Query(..., description="income or expense"),
    month: int | None = Query(default=None),
    year: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_category_breakdown(db, type=type, month=month, year=year)


@router.get("/summary/monthly-trends")
def monthly_trends(db: Session = Depends(get_db)):
    return get_monthly_trends(db)