def budget_50_30_20(income):
    return {
        "Needs (50%)": round(income * 0.5, 2),
        "Wants (30%)": round(income * 0.3, 2),
        "Savings (20%)": round(income * 0.2, 2),
    }

def zero_based_budget(income, category_totals):
    total_spent = category_totals.sum()
    leftover = income - total_spent
    return {
        "total_income": income,
        "total_spent": round(total_spent, 2),
        "leftover": round(leftover, 2),
    }

def savings_projection(monthly_saving, months, annual_rate=0.07):
    """Simple SIP-style future value estimate."""
    r = annual_rate / 12
    fv = 0
    for _ in range(months):
        fv = (fv + monthly_saving) * (1 + r)
    return round(fv, 2)

def emergency_fund_target(monthly_expenses, months_cover=6):
    return round(monthly_expenses * months_cover, 2)