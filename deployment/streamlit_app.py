import streamlit as st
import pandas as pd
import time

# ---------------- Streamlit Setup ----------------
st.set_page_config(page_title="Smart Finance Advisor", page_icon="💸", layout="wide")

# ---------------- CSS Styling ----------------
st.markdown("""
<style>
body { background-color: #f5f7fb; font-family: 'Segoe UI', sans-serif; }
h1, h2, h3 { color: #2f2f4f; }
.chat-bubble {
    border-radius: 16px; padding: 10px 16px; margin: 6px 0;
    width: fit-content; max-width: 80%;
}
.user-bubble { background: #dce4ff; margin-left: auto; text-align: right; }
.bot-bubble { background: #ffffff; border: 1px solid #e2e3e9; }
.segment-card {
    background: #fff; border-radius: 16px; padding: 1rem 1.5rem;
    border: 1px solid #e5e6f0; margin-top: 1rem;
}
.score-bar {
    height: 15px; border-radius: 10px; background: #f1f1f9;
}
.score-fill {
    height: 15px; border-radius: 10px; background: linear-gradient(90deg, #9c8fe5, #b0a8f6);
}
            /* Align everything to the left and reduce width */
.analyzer-container {
    max-width: 420px;
    margin-left: 0 !important;
    margin-right: auto !important;
}

/* Align all Streamlit widgets to the left */
div[data-baseweb="select"],
div[data-baseweb="input"],
div[data-testid="stNumberInput"],
button[kind="primary"] {
    max-width: 380px !important;
    margin-left: 0 !important;
    margin-right: auto !important;
}

/* Make heading and subtext align left */
h1, h2, h3, h4, p {
    text-align: left !important;
}

/* Add some left padding to the container for better spacing */
.block-container {
    padding-left: 3rem;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Demo Dataset ----------------
user_data = pd.DataFrame({
    "User": ["User 001", "User 002", "User 003", "User 004", "User 005"],
    "Income": [65000, 42000, 82000, 55000, 30000],
    "Expenses": [28000, 36000, 60000, 48000, 27000],
    "Savings": [22000, 4000, 15000, 6000, 2000]
})

# ---------------- Layout: Two Columns ----------------
left_col, right_col = st.columns(2)

# ========== LEFT SIDE – Financial Analyzer ==========
with left_col:
    st.title("💰 Financial Analyzer")
    st.caption("Analyze your income, expenses & savings to discover your financial type.")

    selected_user = st.selectbox("Select a User", user_data["User"])
    u = user_data[user_data["User"] == selected_user].iloc[0]

    income = st.number_input("💵 Monthly Income (₹)", value=float(u["Income"]))
    expense = st.number_input("💸 Monthly Expenses (₹)", value=float(u["Expenses"]))
    saving = st.number_input("🏦 Current Savings (₹)", value=float(u["Savings"]))

    if st.button("Analyze My Finances 🧮"):
        with st.spinner("Evaluating your financial behavior..."):
            time.sleep(1.5)
            
            saving_ratio = saving / income if income > 0 else 0
            expense_ratio = expense / income if income > 0 else 0

            # Determine plan
            if saving_ratio > 0.3:
                plan = "🟢 Secure Saver Plan"
                desc = "You're financially disciplined! Try **bonds**, **long-term SIPs**, or **retirement funds**."
            elif 0.2 <= saving_ratio <= 0.3:
                plan = "🟡 Balanced Planner Plan"
                desc = "Nice balance between saving and lifestyle. Try **SIPs**, **short-term mutual funds**, or **ELSS**."
            elif 0.1 <= saving_ratio < 0.2:
                plan = "🔵 Growth Seeker Plan"
                desc = "You can grow your savings faster! Consider **index funds**, **NPS**, or **auto-saving goals**."
            elif expense_ratio > 0.8:
                plan = "🔴 Overspender Plan"
                desc = "Expenses are too high. Focus on **budgeting** and reduce **liabilities** first."
            else:
                plan = "🟣 New Earner Plan"
                desc = "You're early in your financial journey. Build an **emergency fund** and start small SIPs."
            
            score = int((saving_ratio * 100) - (expense_ratio * 15) + 50)
            score = max(0, min(score, 100))

            st.markdown(f"""
            <div class="segment-card">
                <h3>{plan}</h3>
                <p><b>Income:</b> ₹{income:,.0f} | <b>Expenses:</b> ₹{expense:,.0f} | <b>Savings:</b> ₹{saving:,.0f}</p>
                <p><b>📊 Savings Ratio:</b> {saving_ratio*100:.1f}% | <b>💸 Expense Ratio:</b> {expense_ratio*100:.1f}%</p>
                <p><b>🤖 Advisor Suggests:</b> {desc}</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("#### 💡 Financial Health Score")
            st.markdown(f"""
            <div class="score-bar">
                <div class="score-fill" style="width:{score}%;"></div>
            </div>
            <p><b>Score:</b> {score}/100</p>
            """, unsafe_allow_html=True)

# ========== RIGHT SIDE – Chatbot ==========
with right_col:
    st.title("💬 Chat with Your AI Advisor")
    st.caption("Get instant, personalized financial advice!")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "bot", "text": "Hello! 👋 I'm your Smart Finance Advisor. Choose a topic below to get personalized insights!"}
        ]

    for chat in st.session_state.chat_history:
        if chat["role"] == "user":
            st.markdown(f"<div class='chat-bubble user-bubble'>{chat['text']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bubble bot-bubble'>{chat['text']}</div>", unsafe_allow_html=True)

    st.markdown("### 💭 Choose a topic:")
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("💰 Saving Tips"):
            st.session_state.chat_history.append({"role": "user", "text": "Saving Tips"})
            if saving / income > 0.3:
                reply = "Amazing! You’re saving well. Try **diversifying into SIPs or bonds** for long-term gains."
            else:
                reply = "Try to save at least **20–30%** of your income. Automate savings to stay consistent."
            st.session_state.chat_history.append({"role": "bot", "text": reply})
            st.rerun()

    with col2:
        if st.button("📈 Investment Ideas"):
            st.session_state.chat_history.append({"role": "user", "text": "Investment Ideas"})
            if income > 60000 and saving / income > 0.2:
                reply = "Consider **Mutual Funds**, **NPS**, or **Index ETFs** — balanced growth and risk."
            else:
                reply = "Start small with **SIPs** or **Recurring Deposits (RDs)** to build your investment habit."
            st.session_state.chat_history.append({"role": "bot", "text": reply})
            st.rerun()

    with col3:
        if st.button("🧾 Budget Planning"):
            st.session_state.chat_history.append({"role": "user", "text": "Budget Planning"})
            if expense / income > 0.6:
                reply = "Try the **50/30/20 rule** — allocate 50% to needs, 30% wants, 20% savings."
            else:
                reply = "Great budgeting! Track your spending and plan short-term investment goals."
            st.session_state.chat_history.append({"role": "bot", "text": reply})
            st.rerun()
