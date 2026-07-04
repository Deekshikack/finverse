def financial_health_score(income, category_totals, savings_amt, debt_amt=0):
    total_spent = category_totals.sum()
    savings_rate = max(0, (income - total_spent) / income) if income else 0
    debt_ratio = debt_amt / income if income else 0

    savings_score = min(savings_rate / 0.20, 1) * 30      # target 20% savings
    spend_score = max(0, 1 - (total_spent / income)) * 25 if income else 0
    debt_score = max(0, 1 - debt_ratio) * 20
    emergency_score = min(savings_amt / (total_spent * 6), 1) * 15 if total_spent else 0
    investment_score = 10  # placeholder, can wire to real investment data

    total = savings_score + spend_score + debt_score + emergency_score + investment_score
    return round(total, 1), {
        "Savings": round(savings_score, 1),
        "Spending Control": round(spend_score, 1),
        "Debt": round(debt_score, 1),
        "Emergency Fund": round(emergency_score, 1),
        "Investments": round(investment_score, 1),
    }