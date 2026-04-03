def build_financial_insight_prompt(summary: dict, category_breakdown: list[dict]) -> str:
    breakdown_text = "\n".join(
        [f"{item['category']}: {item['total']}" for item in category_breakdown]
    )

    prompt = f"""
You are a personal finance assistant.

Analyze the financial data and respond in plain simple English.

Rules:
- Do not use markdown
- Do not use stars like **
- Do not use bullet points
- Keep the response short
- Write in 3 parts only:
Summary:
Observations:
Suggestion:

Financial Summary:
Total Income: {summary['total_income']}
Total Expense: {summary['total_expense']}
Balance: {summary['balance']}
Transaction Count: {summary['transaction_count']}

Expense Category Breakdown:
{breakdown_text if breakdown_text else "No expense data available"}
"""
    return prompt.strip()