from collections import defaultdict
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.transaction import Transaction


def _apply_month_year_filter(query, month: int | None = None, year: int | None = None):
    if year:
        query = query.filter(Transaction.transaction_date >= datetime(year, 1, 1).date())
        query = query.filter(Transaction.transaction_date <= datetime(year, 12, 31).date())

    if month and year:
        start_date = datetime(year, month, 1).date()
        if month == 12:
            end_date = datetime(year, 12, 31).date()
        else:
            end_date = datetime(year, month + 1, 1).date()
            end_date = end_date.fromordinal(end_date.toordinal() - 1)

        query = query.filter(Transaction.transaction_date >= start_date)
        query = query.filter(Transaction.transaction_date <= end_date)

    return query


def get_financial_summary(db: Session, month: int | None = None, year: int | None = None):
    query = db.query(Transaction)
    query = _apply_month_year_filter(query, month=month, year=year)

    transactions = query.all()

    total_income = sum(t.amount for t in transactions if t.type == "income")
    total_expense = sum(t.amount for t in transactions if t.type == "expense")

    return {
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "balance": round(total_income - total_expense, 2),
        "transaction_count": len(transactions),
    }


def get_category_breakdown(
    db: Session,
    type: str,
    month: int | None = None,
    year: int | None = None,
):
    query = db.query(Transaction).filter(Transaction.type == type.lower().strip())
    query = _apply_month_year_filter(query, month=month, year=year)

    transactions = query.all()
    category_totals = defaultdict(float)

    for transaction in transactions:
        category_totals[transaction.category] += transaction.amount

    result = [
        {"category": category, "total": round(total, 2)}
        for category, total in sorted(category_totals.items(), key=lambda item: item[1], reverse=True)
    ]
    return result


def get_monthly_trends(db: Session):
    transactions = db.query(Transaction).order_by(Transaction.transaction_date.asc()).all()

    monthly_data = defaultdict(lambda: {"income": 0.0, "expense": 0.0})

    for transaction in transactions:
        month_key = transaction.transaction_date.strftime("%Y-%m")
        monthly_data[month_key][transaction.type] += transaction.amount

    return [
        {
            "month": month,
            "income": round(values["income"], 2),
            "expense": round(values["expense"], 2),
        }
        for month, values in sorted(monthly_data.items())
    ]