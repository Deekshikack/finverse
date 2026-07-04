def classify_persona(savings_rate, category_totals, income):
    impulse_categories = ["Shopping", "Dining"]
    impulse_spend = category_totals.reindex(impulse_categories, fill_value=0).sum()
    impulse_ratio = impulse_spend / income if income else 0

    if savings_rate > 0.25:
        return "🐿️ Smart Saver", "You consistently save more than a quarter of your income. Disciplined and future-focused."
    elif impulse_ratio > 0.25:
        return "🛍️ Impulse Spender", "A large chunk of your spend goes to shopping/dining. Small tweaks here free up real money."
    elif savings_rate > 0.15:
        return "⚖️ Balanced Planner", "You balance spending and saving well, with room to optimize further."
    elif savings_rate > 0.05:
        return "🎯 Goal Chaser", "You're saving with purpose but could tighten up discretionary spend."
    else:
        return "🚀 Wealth Builder (Early Stage)", "You're just starting your financial journey — let's build momentum."