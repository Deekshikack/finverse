import streamlit as st
from utils.parser import load_transactions, summarize_by_category
from utils.charts import income_vs_expense_bar, spending_pie, health_gauge
from coordinator import FinanceCoordinator

st.set_page_config(page_title="FinVerse AI+", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

coordinator = FinanceCoordinator()

# ---------------- NAVBAR ---------------- #
st.markdown("""
<div class="navbar">
  <div class="logo">💠 FinVerse AI+</div>
  <div class="menu"><p>Overview</p><p>Agents</p><p>Tutor</p><p>Settings</p></div>
</div>
""", unsafe_allow_html=True)

# ---------------- HERO ---------------- #
st.markdown("""
<div class="hero">
  <h1>Financial Intelligence Platform</h1>
  <p>Six AI agents collaborate to analyse your finances and build a personalised action plan.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUTS ---------------- #
sc1, sc2 = st.columns([1, 2])
with sc1:
    income = st.number_input("Monthly Income (₹)", value=60000, step=1000)
with sc2:
    uploaded = st.file_uploader("Upload Expense Statement (CSV)", type=["csv"])

df = load_transactions(uploaded) if uploaded else load_transactions("sample_data.csv")
category_totals = summarize_by_category(df)
total_spent = category_totals.sum()
savings_amt = max(income - total_spent, 0)

run = st.button("▶ Run Analysis", type="primary")
if run:
    st.session_state["result"] = coordinator.run_monthly_analysis(df, income, category_totals)

result = st.session_state.get("result")

# ---------------- KPI ROW ---------------- #
score_display = result["score"] if result else "—"
c1, c2, c3, c4 = st.columns(4)
for col, title, value in [
    (c1, "Income", f"₹{income:,.0f}"),
    (c2, "Expenses", f"₹{total_spent:,.0f}"),
    (c3, "Savings", f"₹{savings_amt:,.0f}"),
    (c4, "Health Score", f"{score_display}"),
]:
    with col:
        st.markdown(f"""
        <div class="metric">
          <div class="metric-title">{title}</div>
          <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.write("")

# ---------------- DASHBOARD + SUMMARY ---------------- #
left, right = st.columns([2, 1])

with left:
    st.markdown('<div class="card"><h3>Financial Dashboard</h3></div>', unsafe_allow_html=True)
    ch1, ch2 = st.columns(2)
    ch1.plotly_chart(income_vs_expense_bar(income, total_spent), use_container_width=True)
    ch2.plotly_chart(spending_pie(category_totals), use_container_width=True)
    if result:
        st.plotly_chart(health_gauge(result["score"]), use_container_width=True)

with right:
    if result:
        st.markdown(f"""
        <div class="card">
          <h3>Coordinator Summary</h3>
          <hr>
          <b>Persona:</b> {result['persona']}<br>
          <span style="color:#9ca3af;font-size:13px;">{result['persona_desc']}</span>
          <hr>
          {"<br>".join(result['unified_plan'])}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="card">
          <h3>Coordinator Summary</h3>
          <hr>
          Budget analysis pending.<br><br>
          Click "Run Analysis" to begin.
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.markdown("## Agent Execution")

def agent_card(title, step):
    if step is None:
        st.markdown(f'<div class="agent"><h4>{title}</h4>Waiting...</div>', unsafe_allow_html=True)
        return
    css_class = "agent flag" if step.get("flags") or step.get("alerts") else "agent done"
    extra = ""
    for f in step.get("flags", []):
        extra += f"<br><span style='color:#f87171'>⚠ {f}</span>"
    for al in step.get("alerts", []):
        extra += f"<br><span style='color:#f87171'>{al}</span>"
    st.markdown(f"""
    <div class="{css_class}">
      <h4>{title}</h4>
      <b>Finding:</b> {step['finding']}<br>
      <b>Recommendation:</b> {step['recommendation']}
      {extra}
    </div>
    """, unsafe_allow_html=True)

trace = {t["agent"]: t for t in result["trace"]} if result else {}

a, b = st.columns(2)
with a:
    agent_card("🧮 Budget Strategist", trace.get("🧮 Budget Strategist"))
    agent_card("💰 Savings Growth Coach", trace.get("💰 Savings Growth Coach"))
    agent_card("🛡️ Wellness Guardian", trace.get("🛡️ Wellness Guardian"))
with b:
    agent_card("🕵️ Spending Detective", trace.get("🕵️ Spending Detective"))
    st.markdown('<div class="agent"><h4>🎯 Goal Planner</h4>See Goal Planner section below.</div>', unsafe_allow_html=True)
    st.markdown('<div class="agent"><h4>📚 Finance Tutor</h4>Ready — see Tutor section below.</div>', unsafe_allow_html=True)

# ---------------- GOAL PLANNER ---------------- #
st.write("")
st.markdown("## 🎯 Goal Planner")
gcol1, gcol2, gcol3 = st.columns(3)
goal_name = gcol1.text_input("Goal", "New Laptop")
goal_cost = gcol2.number_input("Cost (₹)", value=60000, step=1000)
goal_months = gcol3.number_input("Months", value=6, step=1)
if st.button("Plan Goal"):
    plan = coordinator.plan_goal(goal_name, goal_cost, goal_months, income, category_totals)
    st.info(f"**{plan['finding']}**\n\n{plan['recommendation']}")

# ---------------- TUTOR ---------------- #
st.write("")
st.markdown("## 📚 Finance Tutor")
question = st.text_input("Ask about a finance term (e.g. SIP, compound interest)")
if question:
    ans = coordinator.ask_tutor(question, income=income, total_spent=total_spent)
    st.write(ans["finding"])
    st.caption(ans["recommendation"])

# ---------------- WHAT-IF SIMULATOR ---------------- #
st.write("")
st.markdown("## 🔮 What-If Savings Simulator")
extra = st.slider("Extra monthly saving (₹)", 0, 20000, 2000, step=500)
fv = coordinator.what_if_savings(extra, 12)
st.write(f"Saving an extra ₹{extra}/month → ₹{fv:,.0f} in 1 year (7% annual growth).")