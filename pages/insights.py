import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

st.title("🧠 Smart Insights")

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

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Current Month
today = datetime.today()

current_month = df[
    (df["date"].dt.month == today.month)
    &
    (df["date"].dt.year == today.year)
]

if current_month.empty:
    st.warning("No expenses for this month.")
    st.stop()

st.subheader("📊 Spending Insights")

# Top Category
top_category = (
    current_month.groupby("category")["amount"]
    .sum()
    .idxmax()
)

top_amount = (
    current_month.groupby("category")["amount"]
    .sum()
    .max()
)

st.success(
    f"🏆 Highest Spending Category: {top_category} (₹{top_amount:.2f})"
)

# Category Share
total_spend = current_month["amount"].sum()

category_percent = (
    top_amount / total_spend
) * 100

st.info(
    f"💸 {top_category} accounts for {category_percent:.1f}% of your spending."
)

# Most Expensive Day
current_month["weekday"] = (
    current_month["date"]
    .dt.day_name()
)

expensive_day = (
    current_month.groupby("weekday")["amount"]
    .sum()
    .idxmax()
)

st.warning(
    f"📅 You spend the most on {expensive_day}."
)

# Average Daily Spending
days_active = (
    current_month["date"]
    .dt.date
    .nunique()
)

avg_daily = total_spend / days_active

st.metric(
    "📈 Average Daily Spend",
    f"₹{avg_daily:.2f}"
)

# Monthly Comparison
current_total = total_spend

previous_month = (
    today.month - 1
)

previous_data = df[
    (df["date"].dt.month == previous_month)
    &
    (df["date"].dt.year == today.year)
]

if not previous_data.empty:

    previous_total = previous_data["amount"].sum()

    change = (
        (current_total - previous_total)
        / previous_total
    ) * 100

    if change > 0:
        st.error(
            f"📈 Spending increased by {change:.1f}% compared to last month."
        )
    else:
        st.success(
            f"📉 Spending decreased by {abs(change):.1f}% compared to last month."
        )

# Savings Suggestion
st.subheader("💡 Recommendation")

st.info(
    f"If you reduce your {top_category} spending by just 10%, you could save approximately ₹{top_amount * 0.10:.0f} per month."
)