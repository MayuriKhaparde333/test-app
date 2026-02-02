import streamlit as st
import numpy as np
import joblib

model = joblib.load("diabetes_model.pkl")

st.title("Diabetes Progression Prediction App")

st.write("Enter patient details:")

inputs = []
features = ['age','sex','bmi','bp','s1','s2','s3','s4','s5','s6']

for feature in features:
    val = st.number_input(f"Enter {feature} value")
    inputs.append(val)

if st.button("Predict"):
    prediction = model.predict([inputs])
    st.success(f"Predicted Disease Progression: {prediction[0]:.2f}")
