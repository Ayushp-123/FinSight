import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.title("📊 FinSight Dashboard")

# -------------------------
# Load Expenses
# -------------------------

conn = sqlite3.connect("data/expenses.db")

df = pd.read_sql_query(
    "SELECT * FROM expenses",
    conn
)

conn.close()

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Create month column
df["month"] = df["date"].dt.strftime("%B %Y")

# Available months
# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Month display (e.g. "June 2026")
df["month"] = df["date"].dt.strftime("%B %Y")

# Sort months using actual dates (newest first)
month_df = (
    df[["date", "month"]]
    .drop_duplicates()
    .sort_values("date", ascending=False)
)

months = month_df["month"].unique().tolist()

# Select the latest available month automatically
selected_month = st.selectbox(
    "📅 Select Month",
    months,
    index=0
)

# Filter data
df = df[df["month"] == selected_month]

# Filter data
df = df[df["month"] == selected_month]
if df.empty:
    st.warning("No expenses added yet.")
    st.stop()

# -------------------------
# Load Budget
# -------------------------

budget_conn = sqlite3.connect("data/expenses.db")

budget_cursor = budget_conn.cursor()

budget_cursor.execute("""
CREATE TABLE IF NOT EXISTS budget (
    id INTEGER PRIMARY KEY,
    monthly_budget REAL
)
""")

budget_cursor.execute(
    "SELECT monthly_budget FROM budget WHERE id = 1"
)

budget_result = budget_cursor.fetchone()

budget = budget_result[0] if budget_result else 0

budget_conn.close()

# -------------------------
# Calculations
# -------------------------

total_spent = df["amount"].sum()
total_transactions = len(df)
avg_expense = df["amount"].mean()

remaining = budget - total_spent

# -------------------------
# KPI Cards
# -------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Total Spent",
        f"₹{total_spent:.2f}"
    )

with col2:
    st.metric(
        "📝 Transactions",
        total_transactions
    )

with col3:
    st.metric(
        "📊 Avg Expense",
        f"₹{avg_expense:.2f}"
    )

with col4:
    st.metric(
        "🎯 Budget",
        f"₹{budget:.2f}"
    )

# -------------------------
# Budget Status
# -------------------------

if budget > 0:

    if remaining >= 0:
        st.success(
            f"💚 Remaining Budget: ₹{remaining:.2f}"
        )
    else:
        st.error(
            f"🚨 Budget Exceeded by ₹{abs(remaining):.2f}"
        )

# -------------------------
# Top Category
# -------------------------

top_category = (
    df.groupby("category")["amount"]
    .sum()
    .idxmax()
)

top_amount = (
    df.groupby("category")["amount"]
    .sum()
    .max()
)

st.info(
    f"🏆 Highest Spending Category: {top_category} (₹{top_amount:.2f})"
)

# -------------------------
# Pie Chart
# -------------------------

st.subheader("🥧 Category Distribution")

category_data = (
    df.groupby("category")["amount"]
    .sum()
    .reset_index()
)

fig = px.pie(
    category_data,
    values="amount",
    names="category",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -------------------------
# Recent Expenses
# -------------------------

st.subheader("📋 Recent Expenses")

if "date" in df.columns:
    df = df.sort_values(
        by="date",
        ascending=False
    )

st.dataframe(
    df,
    use_container_width=True
)