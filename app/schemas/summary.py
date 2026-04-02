from pydantic import BaseModel


class SummaryResponse(BaseModel):
    total_income: float
    total_expense: float
    balance: float
    transaction_count: int


class CategoryBreakdownItem(BaseModel):
    category: str
    total: float


class MonthlyTrendItem(BaseModel):
    month: str
    income: float
    expense: float