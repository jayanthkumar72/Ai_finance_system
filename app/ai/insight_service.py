from sqlalchemy.orm import Session

from app.ai.groq_client import get_groq_client
from app.ai.prompt_builder import build_financial_insight_prompt
from app.core.config import settings
from app.services.summary_service import get_financial_summary, get_category_breakdown


def generate_ai_insight(db: Session, month: int | None = None, year: int | None = None) -> str:
    summary = get_financial_summary(db, month=month, year=year)
    expense_breakdown = get_category_breakdown(
        db,
        type="expense",
        month=month,
        year=year,
    )

    if summary["transaction_count"] == 0:
        return "No transactions found yet. Add some income and expense records to generate AI insights."

    prompt = build_financial_insight_prompt(summary, expense_breakdown)

    try:
        client = get_groq_client()

        response = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful personal finance analyst."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
            max_tokens=300,
        )

        return response.choices[0].message.content.strip()

    except Exception as exc:
        return f"AI insight could not be generated right now. Error: {str(exc)}"