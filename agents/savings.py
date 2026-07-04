from utils.calculations import savings_projection, emergency_fund_target

class SavingsGrowthCoach:
    name = "💰 Savings Growth Coach"

    def analyze(self, income, total_spent, monthly_saving=None):
        target = emergency_fund_target(total_spent)

        # Handle overspending case explicitly instead of flooring to 0 silently
        if monthly_saving is None and income - total_spent < 0:
            deficit = total_spent - income
            finding = f"You're overspending by ₹{deficit:,.0f}/month — no surplus available to save or invest right now."
            recommendation = "Fix the budget shortfall first (see Budget Strategist) before setting savings goals."
            return {
                "agent": self.name,
                "finding": finding,
                "recommendation": recommendation,
                "data": {"emergency_target": target, "fv_1yr": 0, "fv_5yr": 0},
            }

        monthly_saving = monthly_saving or max(income - total_spent, 0)
        projection_1yr = savings_projection(monthly_saving, 12)
        projection_5yr = savings_projection(monthly_saving, 60)

        finding = f"At ₹{monthly_saving:,.0f}/month, you'd reach ₹{projection_1yr:,.0f} in 1 year and ₹{projection_5yr:,.0f} in 5 years."
        recommendation = f"Build an emergency fund of ₹{target:,.0f} (6 months expenses) before aggressive investing."

        return {
            "agent": self.name,
            "finding": finding,
            "recommendation": recommendation,
            "data": {"emergency_target": target, "fv_1yr": projection_1yr, "fv_5yr": projection_5yr},
        }

    def what_if(self, extra_saving, months=12):
        return savings_projection(extra_saving, months)