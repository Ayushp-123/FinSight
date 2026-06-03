
import streamlit as st

def load_css():
    with open(".streamlit/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

import streamlit as st

# -----------------------------
# Page Config
# -----------------------------

st.set_page_config(
    page_title="FinSight",
    page_icon="💰",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------

st.markdown("""
<style>

/* Main App Background */
.stApp {
    background-color: #0F172A;
}

/* Metric Cards */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 18px;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
}

[data-testid="metric-container"]:hover {
    transform: translateY(-3px);
    border: 1px solid #7C3AED;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    font-size: 32px;
    font-weight: 700;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Buttons */
.stButton > button {
    border-radius: 12px;
    background-color: #7C3AED;
    color: white;
    border: none;
}

.stButton > button:hover {
    background-color: #6D28D9;
}

/* Cards */
.custom-card {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 15px;
}

/* Hero Section */
.hero {
    text-align: center;
    padding: 30px;
    border-radius: 20px;
    background: linear-gradient(
        135deg,
        #7C3AED,
        #2563EB
    );
}

.hero h1 {
    color: white;
    font-size: 48px;
}

.hero p {
    color: white;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.markdown("# 💰 FinSight")

st.sidebar.markdown("""
### Personal Finance Intelligence

Track expenses.
Analyze spending.
Plan your future.
""")

st.sidebar.success("🚀 Version 1.0")

st.sidebar.info(
    "Turn expenses into insights."
)

# -----------------------------
# Hero Section
# -----------------------------

st.markdown("""
<div class="hero">
    <h1>💰 FinSight</h1>
    <p>Turn expenses into insights.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# -----------------------------
# Quick Overview
# -----------------------------

st.markdown("## 🚀 What FinSight Does")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="custom-card">
    <h3>📊 Analytics</h3>
    Understand where your money goes.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="custom-card">
    <h3>📈 Forecasting</h3>
    Predict future spending patterns.
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="custom-card">
    <h3>🎯 Goals</h3>
    Simulate savings goals and timelines.
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# Workflow Section
# -----------------------------

st.markdown("## 🗺️ Your Financial Journey")

st.markdown("""
```text
➕ Add Expense
        ↓
📊 Dashboard
        ↓
📈 Analytics
        ↓
🧠 Insights
        ↓
🔮 Forecast
        ↓
🎯 Goal Simulator
```
""")