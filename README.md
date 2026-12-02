# Loan Approval Predictor

A beginner-friendly Machine Learning web application built with Python, scikit-learn, and Streamlit to predict whether a loan application is likely to be **Approved** or **Rejected** based on applicant and loan details.

## What This Project Does
- Cleans loan application data and handles missing values.
- Converts text categories into numeric features.
- Explores patterns using charts and compares classification models (**Logistic Regression**, **Decision Tree**, and **Random Forest**).
- Saves the trained model and feature list using `joblib`.
- Provides an interactive web interface (`web.py`) using **Streamlit**.

## Tools & Libraries Used
- Python
- pandas, NumPy
- Matplotlib, Seaborn
- scikit-learn
- joblib
- Streamlit

## How to Run Locally
1. Install the required libraries:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn joblib streamlit
   > **Note on Model File Size:** `loan_approval_model.joblib` (~42 MB) exceeds GitHub's 25 MB browser upload limit, so `web.py`, `feature_columns.joblib`, and `README.md` are uploaded here. Run the model training notebook/script to generate `loan_approval_model.joblib` locally before launching `streamlit run web.py`.
