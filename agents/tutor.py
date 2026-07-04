import re

class FinanceTutor:
    name = "📚 Finance Tutor"

    KB = {
        "compound interest": "Compound interest is interest earned on both your original money and the interest it has already earned — money grows faster over time.",
        "sip": "A SIP (Systematic Investment Plan) lets you invest a fixed amount regularly into mutual funds, averaging out market ups and downs.",
        "credit score": "A credit score reflects how reliably you repay debt. Higher scores mean easier loan approvals and better interest rates.",
        "emergency fund": "An emergency fund is 3-6 months of expenses saved in a liquid account, for unexpected costs like job loss or medical bills.",
        "mutual fund": "A mutual fund pools money from many investors to buy a diversified set of stocks/bonds, managed by a professional fund manager.",
        "tax saving": "Tax saving means using legal deductions and exemptions — like 80C investments, insurance premiums, or NPS — to reduce your taxable income.",
        "emi": "An EMI (Equated Monthly Installment) is a fixed monthly payment made to repay a loan, covering both principal and interest, until the loan is fully paid off.",
    }

    def explain(self, query, income=None, total_spent=None):
        query_lower = query.lower()

        # --- EMI calculation: "emi for 50000 over 12 months at 10%" ---
        if "emi" in query_lower:
            amount_match = re.search(r"(\d[\d,]*)\s*(?:rs|₹|rupees)?", query_lower)
            months_match = re.search(r"(\d+)\s*month", query_lower)
            rate_match = re.search(r"(\d+(?:\.\d+)?)\s*%", query_lower)

            if amount_match:
                principal = float(amount_match.group(1).replace(",", ""))
                months = int(months_match.group(1)) if months_match else 12
                annual_rate = float(rate_match.group(1)) if rate_match else 12.0  # default 12% p.a. if not mentioned
                r = annual_rate / 12 / 100

                if r == 0:
                    emi = principal / months
                else:
                    emi = principal * r * (1 + r) ** months / ((1 + r) ** months - 1)

                total_payment = emi * months
                total_interest = total_payment - principal

                finding = (
                    f"For a ₹{principal:,.0f} purchase over {months} months at {annual_rate}% annual interest, "
                    f"your EMI would be about ₹{emi:,.0f}/month. Total payment: ₹{total_payment:,.0f} "
                    f"(₹{total_interest:,.0f} in interest)."
                )
                recommendation = "Compare this EMI against your leftover monthly income before committing."
                return {"agent": self.name, "finding": finding, "recommendation": recommendation}

        # --- Dynamic calculation: "how many months to save/for ₹X" ---
        months_match = re.search(r"how many months.*?(\d[\d,]*)", query_lower)
        if months_match and income is not None and total_spent is not None:
            amount = float(months_match.group(1).replace(",", ""))
            leftover = income - total_spent
            if leftover <= 0:
                return {
                    "agent": self.name,
                    "finding": f"You currently have no monthly surplus (income ₹{income:,.0f} vs expenses ₹{total_spent:,.0f}), so this goal isn't reachable yet without cutting spend.",
                    "recommendation": "Reduce expenses or increase income first, then re-check this.",
                }
            months_needed = amount / leftover
            return {
                "agent": self.name,
                "finding": f"At your current surplus of ₹{leftover:,.0f}/month, you'd need about {months_needed:.1f} months to save ₹{amount:,.0f}.",
                "recommendation": "Use the Goal Planner below to lock this in with a specific target and timeline.",
            }

        # --- Static keyword lookup ---
        for key, explanation in self.KB.items():
            if key in query_lower:
                return {"agent": self.name, "finding": explanation, "recommendation": "Ask me about other terms anytime!"}

        return {
            "agent": self.name,
            "finding": "I don't have that term yet.",
            "recommendation": "Try: compound interest, SIP, credit score, emergency fund, mutual fund, tax saving, EMI — or ask 'EMI for 50000 over 12 months at 10%' or 'how many months to save 50000'.",
        }