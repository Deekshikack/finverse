class GoalPlanner:
    name = "🎯 Goal Planner"

    def plan(self, goal_name, goal_cost, months, current_leftover):
        monthly_needed = goal_cost / months
        feasible = monthly_needed <= current_leftover

        finding = f"To buy '{goal_name}' (₹{goal_cost:,.0f}) in {months} months, you need to save ₹{monthly_needed:,.0f}/month."
        if feasible:
            recommendation = "Feasible with your current leftover income — set up an auto-transfer."
        else:
            gap = monthly_needed - current_leftover
            recommendation = f"Shortfall of ₹{gap:,.0f}/month. Extend timeline or cut discretionary spend."

        return {
            "agent": self.name,
            "finding": finding,
            "recommendation": recommendation,
            "data": {"monthly_needed": round(monthly_needed, 2), "feasible": feasible},
        }