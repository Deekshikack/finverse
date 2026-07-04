import plotly.express as px
import plotly.graph_objects as go

def income_vs_expense_bar(income, total_spent):
    fig = px.bar(x=["Income", "Expenses"], y=[income, total_spent],
                 color=["Income", "Expenses"],
                 color_discrete_sequence=["#2ecc71", "#e74c3c"])
    fig.update_layout(showlegend=False, title="Income vs Expenses")
    return fig

def spending_pie(category_totals):
    fig = px.pie(values=category_totals.values, names=category_totals.index,
                 title="Spending Breakdown")
    return fig

def health_gauge(score):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": "Financial Health Score"},
        gauge={"axis": {"range": [0, 100]},
               "bar": {"color": "#3498db"},
               "steps": [
                   {"range": [0, 40], "color": "#e74c3c"},
                   {"range": [40, 70], "color": "#f1c40f"},
                   {"range": [70, 100], "color": "#2ecc71"}]}
    ))
    return fig