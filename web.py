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
    [
        "PERSONAL",
        "EDUCATION",
        "MEDICAL",
        "VENTURE",
        "HOMEIMPROVEMENT",
        "DEBTCONSOLIDATION",
    ],
)
prev_loan = st.selectbox("Previous Loan", ["No", "Yes"])

if st.button("Predict Loan Status"):
    row_dict = {
        "Age": age,
        "Person Income": income,
        "Employee Experience": emp_exp,
        "Loan Amount": loan_amt,
        "Loan interest Rate": int_rate,
        "Loan percentage": loan_pct,
        "Credit History": cred_hist,
        "Credit Score": cred_score,
        "Gender_male": 1 if gender == "male" else 0,
        "Education_Bachelor": 1 if education == "Bachelor" else 0,
        "Education_Doctorate": 1 if education == "Doctorate" else 0,
        "Education_High School": 1 if education == "High School" else 0,
        "Education_Master": 1 if education == "Master" else 0,
        "Home Onwership_OTHER": 1 if home_own == "OTHER" else 0,
        "Home Onwership_OWN": 1 if home_own == "OWN" else 0,
        "Home Onwership_RENT": 1 if home_own == "RENT" else 0,
        "Loan Intent_EDUCATION": 1 if loan_intent == "EDUCATION" else 0,
        "Loan Intent_HOMEIMPROVEMENT": 1 if loan_intent == "HOMEIMPROVEMENT" else 0,
        "Loan Intent_MEDICAL": 1 if loan_intent == "MEDICAL" else 0,
        "Loan Intent_PERSONAL": 1 if loan_intent == "PERSONAL" else 0,
        "Loan Intent_VENTURE": 1 if loan_intent == "VENTURE" else 0,
        "Previous Loan_Yes": 1 if prev_loan == "Yes" else 0,
    }

    final_input = pd.DataFrame([row_dict]).reindex(
        columns=feature_cols, fill_value=0
    )
    pred_val = int(model.predict(final_input)[0])
    

    if pred_val == 0:
        st.success("Loan Status: Approved (0)")
    else:
        st.error("Loan Status: Rejected (1)")