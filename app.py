import streamlit as st
import requests

st.set_page_config(page_title="Baby bwt prediction")
st.title("Predict birth weight of your child")

with st.form("prediction_form"):
    gestation = st.number_input("Gestation", format="%.2f")
    parity = st.number_input("Parity", step=1, format="%d")
    age = st.number_input("Age", format="%.2f")
    height = st.number_input("Height", format="%.2f")
    weight = st.number_input("Weight", format="%.2f")
    smoke = st.number_input("Smoke", format="%.2f")

    submit_btn = st.form_submit_button("Predict")

if submit_btn:
    data = {
        "gestation": [gestation],
        "parity": [parity],
        "age": [age],
        "height": [height],
        "weight": [weight],
        "smoke": [smoke]
    }

    try:
        response = requests.post("http://127.0.0.1:5000/predict", json=data)
        result = response.json()
        
        st.success(f"Prediction: {result.get('prediction')}")

    except Exception as e:
        st.error(f"Error: {e}")