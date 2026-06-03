import streamlit as st
import sqlite3

st.title("💰 Budget Management")

conn = sqlite3.connect("data/expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS budget (
    id INTEGER PRIMARY KEY,
    monthly_budget REAL
)
""")

cursor.execute(
    "SELECT monthly_budget FROM budget WHERE id = 1"
)

result = cursor.fetchone()

current_budget = result[0] if result else 5000

budget = st.number_input(
    "Monthly Budget (₹)",
    min_value=0.0,
    value=float(current_budget),
    step=500.0
)

if st.button("Save Budget"):

    cursor.execute("""
    INSERT OR REPLACE INTO budget
    (id, monthly_budget)
    VALUES (1, ?)
    """, (budget,))

    conn.commit()

    st.success("Budget saved successfully ✅")

conn.close()