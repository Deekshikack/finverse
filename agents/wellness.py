from utils.score import financial_health_score

class WellnessGuardian:
    name = "🛡️ Wellness Guardian"

    def check(self, income, category_totals, savings_amt, debt_amt=0):
        score, breakdown = financial_health_score(income, category_totals, savings_amt, debt_amt)

        alerts = []
        if breakdown["Spending Control"] < 15:
            alerts.append("⚠️ Overspending relative to income.")
        if breakdown["Savings"] < 10:
            alerts.append("⚠️ Savings rate is below healthy threshold.")
        if breakdown["Emergency Fund"] < 5:
            alerts.append("⚠️ Emergency fund is critically low.")

        finding = f"Overall Financial Health Score: {score}/100."
        recommendation = "Address flagged alerts first, then focus on long-term investment growth." if alerts else "Great shape — maintain current habits."

        return {
            "agent": self.name,
            "finding": finding,
            "recommendation": recommendation,
            "score": score,
            "breakdown": breakdown,
            "alerts": alerts,
        }