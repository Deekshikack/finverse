from utils.calculations import budget_50_30_20, zero_based_budget

class BudgetStrategist:
    name = "🧮 Budget Strategist"

    def analyze(self, income, category_totals):
        rule_5030_20 = budget_50_30_20(income)
        zero_based = zero_based_budget(income, category_totals)
        finding = f"Based on ₹{income:,.0f} income, spent ₹{zero_based['total_spent']:,.0f}, leftover ₹{zero_based['leftover']:,.0f}."
        recommendation = "Follow 50/30/20 split: allocate savings first, then needs, then wants." \
            if zero_based["leftover"] < rule_5030_20["Savings (20%)"] else \
            "You're on track — keep savings allocation consistent."
        return {
            "agent": self.name,
            "finding": finding,
            "recommendation": recommendation,
            "data": {"50_30_20": rule_5030_20, "zero_based": zero_based},
        }