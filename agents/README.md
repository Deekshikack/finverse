# FinVerse AI+

A multi-agent personal finance coach where six specialized AI agents collaborate to analyze your spending, detect financial leaks, build personalized budgets, plan savings goals, and monitor your overall financial wellness.

Instead of a single chatbot, FinVerse AI+ uses a Finance Coordinator that routes your data to six specialist agents and merges their findings into one unified monthly action plan, with a visible reasoning trace, financial health score, and personality-based insights.

## Agents

- **Budget Strategist** - builds personalized budgets using 50/30/20 and zero-based methods
- **Spending Detective** - flags duplicate charges, subscription overload, and spending spikes
- **Savings Growth Coach** - projects savings growth and calculates emergency fund targets
- **Goal Planner** - turns goals such as a phone, laptop, or trip into actionable savings plans
- **Finance Tutor** - explains finance concepts and performs live EMI and savings calculations
- **Wellness Guardian** - computes a holistic Financial Health Score with proactive alerts

## Features

- Financial Health Score with a visual gauge
- AI-classified financial persona (Smart Saver, Impulse Spender, Goal Chaser, and others)
- Interactive dashboard showing income vs expenses and spending breakdown
- Goal planner with feasibility checks
- What-if savings simulator
- Conversational Finance Tutor with real EMI and savings math

## Tech Stack

Python, Streamlit, Pandas, Plotly

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```