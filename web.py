import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Loan Approval Predictor", page_icon="🏦")
st.title("🏦 Loan Approval Predictor")
st.write("Enter applicant details below and click **Predict Loan Status**.")

model = joblib.load("loan_approval_model.joblib")
feature_cols = joblib.load("feature_columns.joblib")

age = st.number_input("Age", min_value=18, max_value=100, value=25)
income = st.number_input(
    "Person Income", min_value=0, max_value=5000000, value=60000, step=1000
)
emp_exp = st.number_input(
    "Employee Experience (years)", min_value=0, max_value=60, value=2
)
loan_amt = st.number_input(
    "Loan Amount", min_value=500, max_value=1000000, value=12000, step=500
)
int_rate = st.number_input(
    "Loan interest Rate (%)",
    min_value=1.0,
    max_value=40.0,
    value=11.5,
    step=0.1,
)
loan_pct = st.number_input(
    "Loan percentage (Loan Amount / Income)",
    min_value=0.0,
    max_value=2.0,
    value=0.20,
    step=0.01,
)
cred_hist = st.number_input(
    "Credit History (years)", min_value=0, max_value=50, value=3
)
cred_score = st.number_input(
    "Credit Score", min_value=300, max_value=900, value=650
)

gender = st.selectbox("Gender", ["female", "male"])
education = st.selectbox(
    "Education", ["High School", "Bachelor", "Master", "Associate", "Doctorate"]
)
home_own = st.selectbox("Home Ownership", ["RENT", "MORTGAGE", "OWN", "OTHER"])
loan_intent = st.selectbox(
    "Loan Intent",
    ["PERSONAL", "EDUCATION", "MEDICAL", "VENTURE", "HOMEIMPROVEMENT", "DEBTCONSOLIDATION"],
)
prev_loan = st.selectbox("Previous Loan", ["No", "Yes"])

if st.button("Predict Loan Status"):
  raw_input = pd.DataFrame([{
      "Age": age,
      "Person Income": income,
      "Employee Experience": emp_exp,
      "Loan Amount": loan_amt,
      "Loan interest Rate": int_rate,
      "Loan percentage": loan_pct,
      "Credit History": cred_hist,
      "Credit Score": cred_score,
      "Gender": gender,
      "Education": education,
      "Home Onwership": home_own,
      "Loan Intent": loan_intent,
      "Previous Loan": prev_loan,
  }])

  encoded_input = pd.get_dummies(raw_input, drop_first=True, dtype=int)
  final_input = encoded_input.reindex(columns=feature_cols, fill_value=0)

  prediction = model.predict(final_input)[0]

  if prediction == 1:
    st.success("Loan Status: Approved (1)")
  else:
    st.error("Loan Status: Rejected (0)")