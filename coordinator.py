from agents.budget import BudgetStrategist
from agents.detective import SpendingDetective
from agents.savings import SavingsGrowthCoach
from agents.goals import GoalPlanner
from agents.tutor import FinanceTutor
from agents.wellness import WellnessGuardian
from utils.personality import classify_persona

class FinanceCoordinator:
    def __init__(self):
        self.budget_agent = BudgetStrategist()
        self.detective_agent = SpendingDetective()
        self.savings_agent = SavingsGrowthCoach()
        self.goal_agent = GoalPlanner()
        self.tutor_agent = FinanceTutor()
        self.wellness_agent = WellnessGuardian()

    def run_monthly_analysis(self, df, income, category_totals):
        total_spent = category_totals.sum()
        savings_amt = max(income - total_spent, 0)

        trace = []
        trace.append(self.budget_agent.analyze(income, category_totals))
        trace.append(self.detective_agent.investigate(df, category_totals))
        trace.append(self.savings_agent.analyze(income, total_spent))
        wellness_result = self.wellness_agent.check(income, category_totals, savings_amt)
        trace.append(wellness_result)

        savings_rate = savings_amt / income if income else 0
        persona, persona_desc = classify_persona(savings_rate, category_totals, income)

        unified_plan = self._synthesize(trace)

        return {
            "trace": trace,
            "persona": persona,
            "persona_desc": persona_desc,
            "unified_plan": unified_plan,
            "score": wellness_result["score"],
            "breakdown": wellness_result["breakdown"],
        }

    def _synthesize(self, trace):
        lines = []
        for step in trace:
            lines.append(f"• {step['recommendation']}")
        return lines

    def plan_goal(self, goal_name, goal_cost, months, income, category_totals):
        leftover = income - category_totals.sum()
        return self.goal_agent.plan(goal_name, goal_cost, months, leftover)

    def ask_tutor(self, question, income=None, total_spent=None):
        return self.tutor_agent.explain(question, income=income, total_spent=total_spent)

    def what_if_savings(self, extra, months=12):
        return self.savings_agent.what_if(extra, months)