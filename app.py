import streamlit as st
import pandas as pd
import joblib
import json

st.title('Heart Disease Risk Prediction App')
st.write('Enter patient health information to predict heart disease risk.')

model = joblib.load('model/heart_disease_risk_model.pkl')

with open('model/features.json', 'r') as f:
    features = json.load(f)

user_input = {}
for feature in features:
    user_input[feature] = st.number_input(feature, value=0.0)

input_df = pd.DataFrame([user_input])

if st.button('Predict'):
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1] if hasattr(model, 'predict_proba') else None

    if prediction == 1:
        st.error('Prediction: Higher heart disease risk')
    else:
        st.success('Prediction: Lower heart disease risk')

    if probability is not None:
        st.write(f'Estimated probability of risk: {probability:.2f}')