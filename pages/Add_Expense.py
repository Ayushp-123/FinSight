import streamlit as st
import sqlite3
from datetime import date

st.title("➕ Add Expense")

amount = st.number_input(
    "Amount (₹)",
    min_value=0.0,
    step=1.0
)

category = st.selectbox(
    "Category",
    [
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Entertainment",
        "Education",
        "Other"
    ]
)

description = st.text_input(
    "Description"
)

expense_date = st.date_input(
    "Date",
    value=date.today()
)

if st.button("Save Expense"):
    
    conn = sqlite3.connect("data/expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (amount, category, description, date)
        VALUES (?, ?, ?, ?)
    """,
    (
        amount,
        category,
        description,
        str(expense_date)
    ))

    conn.commit()
    conn.close()

    st.success("Expense saved successfully ✅")