import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
import calendar

st.title("📈 Spending Forecast")

# Load Data
conn = sqlite3.connect("data/expenses.db")
df = pd.read_sql_query(
    "SELECT * FROM expenses",
    conn
)
conn.close()

if df.empty:
    st.warning("No expenses available.")
    st.stop()

# Convert date column
df["date"] = pd.to_datetime(df["date"])

today = datetime.today()

current_month_data = df[
    (df["date"].dt.month == today.month)
    &
    (df["date"].dt.year == today.year)
]

if current_month_data.empty:
    st.warning("No expenses found for this month.")
    st.stop()

# Current Month Stats
current_spend = current_month_data["amount"].sum()

days_passed = today.day

days_in_month = calendar.monthrange(
    today.year,
    today.month
)[1]

predicted_spend = (
    current_spend / days_passed
) * days_in_month

# Budget Input
st.subheader("💰 Monthly Budget")

budget = st.number_input(
    "Enter Monthly Budget (₹)",
    min_value=0.0,
    value=5000.0,
    step=500.0
)

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Current Spend",
        f"₹{current_spend:.2f}"
    )

with col2:
    st.metric(
        "Predicted Month-End",
        f"₹{predicted_spend:.2f}"
    )

with col3:
    st.metric(
        "Budget",
        f"₹{budget:.2f}"
    )

# Budget Analysis
st.subheader("📊 Budget Analysis")

difference = budget - predicted_spend

if difference >= 0:
    st.success(
        f"✅ You are likely to stay within budget. Remaining: ₹{difference:.2f}"
    )
else:
    st.error(
        f"⚠️ You may exceed your budget by ₹{abs(difference):.2f}"
    )

# What-If Simulator
st.subheader("🚀 What-If Simulator")

daily_reduction = st.slider(
    "Reduce Daily Spending By (₹)",
    0,
    500,
    20
)

monthly_saving = daily_reduction * days_in_month
yearly_saving = monthly_saving * 12

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Monthly Savings",
        f"₹{monthly_saving}"
    )

with col2:
    st.metric(
        "Yearly Savings",
        f"₹{yearly_saving}"
    )

st.info(
    f"If you spend ₹{daily_reduction} less per day, you could save ₹{yearly_saving:,} per year."
)