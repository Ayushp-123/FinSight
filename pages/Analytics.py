import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.title("📊 Analytics")

# Load data
conn = sqlite3.connect("data/expenses.db")

df = pd.read_sql_query(
    "SELECT * FROM expenses",
    conn
)

conn.close()

if df.empty:
    st.warning("No expenses available.")
    st.stop()

# Date conversion
df["date"] = pd.to_datetime(df["date"])

# ----------------------------------
# Monthly Spending Trend
# ----------------------------------

st.subheader("📈 Monthly Spending Trend")

monthly_data = (
    df.groupby(
        df["date"].dt.strftime("%Y-%m")
    )["amount"]
    .sum()
    .reset_index()
)

fig1 = px.line(
    monthly_data,
    x="date",
    y="amount",
    markers=True,
    title="Monthly Spending"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# ----------------------------------
# Category Analysis
# ----------------------------------

st.subheader("🥧 Category Analysis")

category_data = (
    df.groupby("category")["amount"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    category_data,
    x="category",
    y="amount",
    title="Expenses by Category"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ----------------------------------
# Weekday Analysis
# ----------------------------------

st.subheader("📅 Spending by Weekday")

df["weekday"] = df["date"].dt.day_name()

weekday_data = (
    df.groupby("weekday")["amount"]
    .sum()
    .reset_index()
)

weekday_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

weekday_data["weekday"] = pd.Categorical(
    weekday_data["weekday"],
    categories=weekday_order,
    ordered=True
)

weekday_data = weekday_data.sort_values(
    "weekday"
)

fig3 = px.bar(
    weekday_data,
    x="weekday",
    y="amount",
    title="Spending by Day"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ----------------------------------
# Highest Expense
# ----------------------------------

st.subheader("🏆 Highlights")

highest_expense = df.loc[
    df["amount"].idxmax()
]

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Highest Expense",
        f"₹{highest_expense['amount']:.2f}"
    )

with col2:
    st.metric(
        "Total Transactions",
        len(df)
    )

st.info(
    f"""
    Biggest Expense:
    {highest_expense['description']}
    ({highest_expense['category']})
    """
)

# ----------------------------------
# Category Ranking
# ----------------------------------

st.subheader("🥇 Category Ranking")

ranking = (
    df.groupby("category")["amount"]
    .sum()
    .sort_values(
        ascending=False
    )
    .reset_index()
)

st.dataframe(
    ranking,
    use_container_width=True
)