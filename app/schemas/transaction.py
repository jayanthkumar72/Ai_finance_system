from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class TransactionBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=255)
    amount: float = Field(..., gt=0)
    type: str = Field(..., description="income or expense")
    category: str = Field(..., min_length=2, max_length=100)
    transaction_date: date
    notes: Optional[str] = None

    @field_validator("type")
    @classmethod
    def validate_type(cls, value: str):
        value = value.lower().strip()
        if value not in {"income", "expense"}:
            raise ValueError("type must be either 'income' or 'expense'")
        return value

    @field_validator("category")
    @classmethod
    def normalize_category(cls, value: str):
        return value.strip().lower()

    @field_validator("title")
    @classmethod
    def normalize_title(cls, value: str):
        return value.strip()


class TransactionCreate(TransactionBase):
    pass


class TransactionUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=2, max_length=255)
    amount: Optional[float] = Field(None, gt=0)
    type: Optional[str] = None
    category: Optional[str] = Field(None, min_length=2, max_length=100)
    transaction_date: Optional[date] = None
    notes: Optional[str] = None

    @field_validator("type")
    @classmethod
    def validate_type(cls, value: Optional[str]):
        if value is None:
            return value
        value = value.lower().strip()
        if value not in {"income", "expense"}:
            raise ValueError("type must be either 'income' or 'expense'")
        return value


class TransactionResponse(TransactionBase):
    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}