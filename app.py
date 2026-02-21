import streamlit as st
import pandas as pd
import joblib

# Loading the saved pipeline
model = joblib.load("fraud_detection.pkl")

st.title("Fraud Detection Prediction App")
st.markdown("Please enter the transaction details and use the predict button")
st.divider()

# User input widget
transaction_type = st.selectbox("Select Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEPOSIT"])



amount = st.number_input("Amount", min_value=0.0, value=1000.0)
oldbalanceOrg = st.number_input("Old Balance (Sender)", min_value=0.0, value=10000.0)
newbalanceOrig = st.number_input("New Balance (Sender)", min_value=0.0, value=9000.0)
oldbalanceDest = st.number_input("Old Balance (Receiver)", min_value=0.0, value=0.0)
newbalanceDest = st.number_input("New Balance (Receiver)", min_value=0.0, value=0.0)

if st.button("Predict"):
    # Create a dataframe for the model to process
    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    # Generate prediction
    prediction = model.predict(input_data)[0]

    # Display result
    st.subheader(f"Prediction: {int(prediction)}")

    # Visual feedback based on result
    if prediction == 1:
        st.error("This transaction can be fraud")
    else:
        st.success("This transaction looks like it is not a fraud")