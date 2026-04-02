from pydantic import BaseModel


class InsightRequest(BaseModel):
    month: int | None = None
    year: int | None = None


class InsightResponse(BaseModel):
    insight: str