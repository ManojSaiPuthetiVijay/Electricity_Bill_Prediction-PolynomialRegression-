#Create Streamlit application – app.py
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load('electricity_model.pkl')

# Application title
st.title("⚡ Electricity Bill Prediction")

st.write(
    "Estimate your monthly electricity bill "
    "based on household information."
)

st.divider()

# Input 1: Occupants
occupants = st.number_input(
    "Number of Occupants",
    min_value=1,
    max_value=20,
    value=3,
    step=1
)

# Input 2: Units Consumed
units = st.number_input(
    "Monthly Electricity Consumption (Units)",
    min_value=0,
    max_value=2000,
    value=180,
    step=10
)

# Input 3: Appliances
appliances = st.number_input(
    "Number of Electrical Appliances",
    min_value=1,
    max_value=50,
    value=7,
    step=1
)

st.divider()

# Prediction button
if st.button("Predict Electricity Bill", type="primary"):

    # Create input DataFrame
    input_data = pd.DataFrame({
        'Occupants': [occupants],
        'Units_Consumed': [units],
        'Appliances': [appliances]
    })

    # Predict bill
    prediction = model.predict(input_data)[0]

    # Display result
    st.success(
        f"Estimated Monthly Electricity Bill: ₹{prediction:,.2f}"
    )
