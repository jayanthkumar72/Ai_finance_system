from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.schemas.insight import InsightRequest, InsightResponse
from app.ai.insight_service import generate_ai_insight

router = APIRouter()


@router.post("/insights", response_model=InsightResponse)
def get_ai_insights(payload: InsightRequest, db: Session = Depends(get_db)):
    insight = generate_ai_insight(db, month=payload.month, year=payload.year)
    return {"insight": insight}