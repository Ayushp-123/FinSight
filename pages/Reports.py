import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

st.title("📄 Monthly Report")

conn = sqlite3.connect("data/expenses.db")

df = pd.read_sql_query(
    "SELECT * FROM expenses",
    conn
)

conn.close()

if df.empty:
    st.warning("No expenses available.")
    st.stop()

df["date"] = pd.to_datetime(df["date"])

today = datetime.today()

current_month = df[
    (df["date"].dt.month == today.month)
    &
    (df["date"].dt.year == today.year)
]

if current_month.empty:
    st.warning("No expenses found for this month.")
    st.stop()

# -----------------------
# Summary Metrics
# -----------------------

total_spent = current_month["amount"].sum()

transactions = len(current_month)

avg_expense = current_month["amount"].mean()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Total Spend",
        f"₹{total_spent:.2f}"
    )

with col2:
    st.metric(
        "📝 Transactions",
        transactions
    )

with col3:
    st.metric(
        "📊 Avg Expense",
        f"₹{avg_expense:.2f}"
    )

# -----------------------
# Top Category
# -----------------------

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
    f"🏆 Top Category: {top_category} (₹{top_amount:.2f})"
)

# -----------------------
# Highest Expense
# -----------------------

highest_expense = current_month.loc[
    current_month["amount"].idxmax()
]

st.info(
    f"""
    💸 Highest Expense

    Amount: ₹{highest_expense['amount']:.2f}

    Category: {highest_expense['category']}

    Description: {highest_expense['description']}
    """
)

# -----------------------
# Spending By Category
# -----------------------

st.subheader("📊 Category Summary")

category_summary = (
    current_month.groupby("category")["amount"]
    .sum()
    .reset_index()
    .sort_values(
        by="amount",
        ascending=False
    )
)

st.dataframe(
    category_summary,
    use_container_width=True
)

# -----------------------
# Insights Summary
# -----------------------

st.subheader("🧠 Report Insights")

percentage = (
    top_amount / total_spent
) * 100

st.write(
    f"• {top_category} represents {percentage:.1f}% of your monthly spending."
)

st.write(
    f"• Average expense per transaction is ₹{avg_expense:.2f}."
)

st.write(
    f"• Total transactions this month: {transactions}."
)

st.write(
    f"• Biggest single expense was ₹{highest_expense['amount']:.2f}."
)

# -----------------------
# Download CSV
# -----------------------

csv = current_month.to_csv(
    index=False
)

st.download_button(
    label="📥 Download Monthly Report",
    data=csv,
    file_name="monthly_report.csv",
    mime="text/csv"
)