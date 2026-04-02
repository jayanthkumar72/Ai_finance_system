def build_financial_insight_prompt(summary: dict, category_breakdown: list[dict]) -> str:
    breakdown_text = "\n".join(
        [f"- {item['category']}: {item['total']}" for item in category_breakdown]
    )

    prompt = f"""
You are a smart personal finance assistant.

Analyze the following financial data and provide:
1. A short summary of the user's spending
2. Important observations
3. One practical suggestion to improve finances

Financial Summary:
- Total Income: {summary['total_income']}
- Total Expense: {summary['total_expense']}
- Balance: {summary['balance']}
- Transaction Count: {summary['transaction_count']}

Expense Category Breakdown:
{breakdown_text if breakdown_text else "- No expense data available"}

Keep the answer concise, helpful, and easy to understand.
"""
    return prompt.strip()