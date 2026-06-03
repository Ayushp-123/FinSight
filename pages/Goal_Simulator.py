import streamlit as st

st.title("🎯 Goal Simulator")

goal_name = st.text_input(
    "Goal Name",
    placeholder="New Laptop"
)

goal_amount = st.number_input(
    "Goal Cost (₹)",
    min_value=1.0,
    value=60000.0,
    step=1000.0
)

monthly_saving = st.number_input(
    "Monthly Savings (₹)",
    min_value=1.0,
    value=1500.0,
    step=100.0
)

if monthly_saving > 0:

    months_needed = goal_amount / monthly_saving

    st.metric(
        "Months Needed",
        f"{months_needed:.1f}"
    )

    st.success(
        f"You can achieve '{goal_name}' in approximately {months_needed:.1f} months."
    )

st.subheader("🚀 Improve Your Goal Timeline")

extra_saving = st.slider(
    "Additional Monthly Saving (₹)",
    0,
    5000,
    500
)

new_saving = monthly_saving + extra_saving

new_months = goal_amount / new_saving

st.metric(
    "New Timeline",
    f"{new_months:.1f} Months"
)

saved_time = months_needed - new_months

st.info(
    f"By saving ₹{extra_saving}/month more, you reach your goal {saved_time:.1f} months earlier."
)