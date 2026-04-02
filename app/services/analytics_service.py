def calculate_savings_rate(total_income: float, total_expense: float) -> float:
    if total_income <= 0:
        return 0.0
    savings = total_income - total_expense
    return round((savings / total_income) * 100, 2)