import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/co2_model.pkl")

st.title("🚗 CO2 Emission Predictor")

st.write("Enter vehicle details to predict CO2 emissions")

# Inputs
engine_size = st.number_input("Engine Size (L)", 0.5, 10.0, 2.0)
cylinders = st.number_input("Cylinders", 2, 16, 4)

fuel_comb_l = st.number_input("Fuel Consumption Comb (L/100 km)", 1.0, 30.0, 8.0)
fuel_comb_mpg = st.number_input("Fuel Consumption Comb (mpg)", 5.0, 100.0, 30.0)

transmission = st.selectbox("Transmission", ["A", "AM", "AS", "M"])
fuel_type = st.selectbox("Fuel Type", ["X", "Z", "D", "E"])
vehicle_class = st.selectbox("Vehicle Class", ["SUV", "Compact", "Mid-size", "Pickup"])

# Create dataframe
input_data = pd.DataFrame({
    'Engine Size(L)': [engine_size],
    'Cylinders': [cylinders],
    'Fuel Consumption(Comb (L/100 km))': [fuel_comb_l],
    'Fuel Consumption(Comb (mpg))': [fuel_comb_mpg],
    'Transmission': [transmission],
    'Fuel Type': [fuel_type],
    'Vehicle Class': [vehicle_class]
})

# Prediction
if st.button("Predict CO2 Emission"):
    
    prediction = model.predict(input_data)
    
    st.success(f"Predicted CO2 Emission: {prediction[0]:.2f} g/km")