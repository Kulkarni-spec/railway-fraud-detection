import joblib
import pandas as pd
import numpy as np

# Load model
model = joblib.load("fraud_model.joblib")

# Column names (exactly as used in training)
columns = ['booking_type','ticket_price','account_balance','avg_monthly_spend','is_early_morning','hour_of_booking']

# Example 1 — suspicious Tatkal early-morning high price
sample1 = pd.DataFrame([[2, 1200.0, 5000.0, 3800.0, 1, 3]], columns=columns)
prob1 = model.predict_proba(sample1)[0][1]
print("\n🚄 Sample 1: Tatkal, Early Morning, High Price")
print("Fraud Probability:", round(prob1, 2))
print("Prediction:", "🚨 Fraudulent" if prob1 > 0.4 else "✅ Legitimate")

# Example 2 — normal off-peak regular booking
sample2 = pd.DataFrame([[1, 450.0, 3000.0, 2550.0, 0, 11]], columns=columns)
prob2 = model.predict_proba(sample2)[0][1]
print("\n🎟️ Sample 2: Normal Midday Booking")
print("Fraud Probability:", round(prob2, 2))
print("Prediction:", "🚨 Fraudulent" if prob2 > 0.4 else "✅ Legitimate")
