


import streamlit as st
import numpy as np
import joblib
import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF
from io import BytesIO
import base64


# -------------------------------
# Load Model
# -------------------------------

# -------------------------------
# Load Model
# -------------------------------
model = joblib.load("fraud_model.joblib")

# -------------------------------
# Streamlit Page Config
# -------------------------------

st.set_page_config(page_title="🚄 Railway Fraud Detector", layout="centered", page_icon="🚄")

# -------------------------------
# Sidebar
# -------------------------------

# -------------------------------
# Multi-language Support
# -------------------------------



lang = st.sidebar.selectbox("🌐 Language / भाषा", ["English", "हिंदी"])

with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/train.png", width=80)
    st.markdown("<h2 style='text-align:center; color:#1976D2;'>TicketShield AI</h2>", unsafe_allow_html=True)
    st.markdown("<div style='text-align:center; color:#555;'>AI-Powered Railway Ticket Fraud Detector</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("""
    <b>How it works:</b>
    <ul>
    <li>Enter booking details</li>
    <li>Click <b>Predict</b></li>
    <li>See instant fraud verdict</li>
    </ul>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.info("👥 Social Impact: Ensures fair ticket access and curbs black marketing.")
    st.markdown("---")
    st.caption("Made with ❤️ using Streamlit")

st.markdown("""
<div style='background: linear-gradient(90deg, #1976D2 0%, #42a5f5 100%); padding: 18px 0 10px 0; border-radius: 8px; margin-bottom: 10px;'>
<h1 style='text-align: center; color: white; margin-bottom:0;'>🚄 TicketShield AI</h1>
<h4 style='text-align: center; color: #e3f2fd; margin-top:0;'>Tech for Good — Preventing Black Marketing & Fare Evasion</h4>
</div>
""", unsafe_allow_html=True)

# -------------------------------
# Booking Input Form
# -------------------------------

st.markdown("---")


st.subheader("🧾 Enter Booking Details")



with st.form("booking_form"):
    col1, col2 = st.columns(2)
    with col1:
        booking_type = st.selectbox("Booking Type", ["Normal", "Tatkal"])
        ticket_price = st.number_input("Ticket Price (₹)", 50, 10000, 1200)
        account_balance = st.number_input("Account Balance (₹)", 0, 200000, 5000)
    with col2:
        avg_monthly_spend = st.number_input("Avg. Monthly Spend (₹)", 0, 200000, 4000)
        is_early_morning = st.selectbox("Is Early Morning?", ["No", "Yes"])
        hour_of_booking = st.slider("Hour of Booking (0–23)", 0, 23, 12)
    submitted = st.form_submit_button("🚀 Predict Fraud")

# Map inputs to model features


sample_input = np.array([[ 
    2 if booking_type in ["Tatkal", "तत्काल"] else 1,
    ticket_price,
    account_balance,
    avg_monthly_spend,
    1 if is_early_morning in ["Yes", "हाँ"] else 0,
    hour_of_booking
]])


# -------------------------------
# Fraud Prediction with Progress Bar
# -------------------------------

# -------------------------------
# Prediction History (Session State)
# -------------------------------
if 'history' not in st.session_state:
    st.session_state['history'] = []

if 'submitted' in locals() and submitted:
    with st.spinner('Analyzing booking...'):
        import time
        progress = st.progress(0)
        for i in range(1, 101, 10):
            time.sleep(0.03)
            progress.progress(i)
        prob = model.predict_proba(sample_input)[0][1]
        verdict = "🚨 Fraudulent" if prob > 0.4 else "✅ Legitimate"
        st.markdown("---")
        st.subheader("📊 Prediction Result")
        st.write(f"**Fraud Probability:** <span style='color:#1976D2;font-size:22px'><b>{round(prob*100, 2)}%</b></span>", unsafe_allow_html=True)
        if verdict.startswith("✅"):
            st.success(verdict + " — This booking looks safe!")
            st.balloons()
        else:
            st.error(verdict + " — Suspicious booking detected!")
            st.snow()
        # Save to history
        st.session_state['history'].append({
            'Booking Type': booking_type,
            'Ticket Price': ticket_price,
            'Account Balance': account_balance,
            'Avg. Monthly Spend': avg_monthly_spend,
            'Early Morning': is_early_morning,
            'Hour': hour_of_booking,
            'Probability': round(prob*100, 2),
            'Verdict': verdict
        })

    # -------------------------------
    # Downloadable PDF Report
    # -------------------------------
    def create_pdf(data):
        import re
        def remove_non_ascii(text):
            return re.sub(r'[^\x00-\x7F]+', '', str(text))
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=16)
        pdf.cell(200, 10, txt=remove_non_ascii("Railway Fraud Prediction Report"), ln=True, align='C')
        pdf.set_font("Arial", size=12)
        pdf.ln(10)
        for k, v in data.items():
            pdf.cell(0, 10, f"{remove_non_ascii(k)}: {remove_non_ascii(v)}", ln=True)
        pdf.ln(5)
        pdf.cell(0, 10, f"Generated on: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
        pdf_bytes = pdf.output(dest='S').encode('latin1')
        return pdf_bytes

    st.download_button(
        label="Download Report (PDF)",
        data=create_pdf(st.session_state['history'][-1]) if st.session_state['history'] else b'',
        file_name="fraud_report.pdf",
        mime="application/pdf"
    )



# -------------------------------
# More Visualizations
# -------------------------------
st.markdown("---")
with st.expander("📈 Show Visualizations"):
    if st.checkbox("Show Fraud Heatmap by Hour"):
        try:
            df = pd.read_csv("data/PS_20174392719_1491204439457_log.csv")
            df['hour_of_day'] = np.random.randint(0,24,len(df))  # Simulate hour
            df['isFraud'] = df['isFraud'].astype(int)
            hourly_fraud = df.groupby('hour_of_day')['isFraud'].mean()
            st.bar_chart(hourly_fraud)
        except FileNotFoundError:
            st.warning("CSV dataset not found. Place it in `data/` folder as `PS_20174392719_1491204439457_log.csv`.")
    if st.checkbox("Show Booking Type Pie Chart (Session)"):
        hist = st.session_state['history']
        if hist:
            types = [h['Booking Type'] for h in hist]
            labels, counts = np.unique(types, return_counts=True)
            fig, ax = plt.subplots()
            ax.pie(counts, labels=labels, autopct='%1.1f%%', startangle=90)
            ax.axis('equal')
            st.pyplot(fig)
        else:
            st.info("No session data yet.")
    if st.checkbox("Show Prediction History Table"):
        hist = st.session_state['history']
        if hist:
            st.dataframe(pd.DataFrame(hist))
        else:
            st.info("No session data yet.")



# -------------------------------
# Feedback Widget
# -------------------------------
st.markdown("---")
st.subheader("💬 Feedback")
feedback = st.text_area("Share your feedback or suggestions:")
if st.button("Submit Feedback"):
    if feedback.strip():
        st.success("Thank you for your feedback!")
    else:
        st.warning("Please enter some feedback before submitting.")


# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.markdown(
    "<div style='text-align:center; color:gray;'>Made with ❤️ | <a href=\"https://streamlit.io\" target=\"_blank\">Powered by Streamlit</a></div>",
    unsafe_allow_html=True
)
