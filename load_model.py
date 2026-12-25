import joblib
import pandas as pd

# Load saved model
model = joblib.load("credit_risk_model.pkl")

print("Credit Risk Model Loaded Successfully!")

# Enter new customer details
new_customer = pd.DataFrame({
    'person_age': [28],
    'person_income': [45000],
    'person_home_ownership': ['RENT'],
    'person_emp_length': [3.0],
    'loan_intent': ['PERSONAL'],
    'loan_grade': ['B'],
    'loan_amnt': [10000],
    'loan_int_rate': [11.5],
    'loan_percent_income': [0.22],
    'cb_person_default_on_file': ['N'],
    'cb_person_cred_hist_length': [5]
})

# Predict
prediction = model.predict(new_customer)
probability = model.predict_proba(new_customer)

print("\nLoan Risk Prediction:")

print("Predicted Status:", prediction[0])
print("Non-Default Probability:", round(probability[0][0] * 100, 2), "%")
print("Default Probability:", round(probability[0][1] * 100, 2), "%")

if prediction[0] == 0:
    print("Result: Potential Non-Default Risk")
else:
    print("Result: Potential Default Risk")