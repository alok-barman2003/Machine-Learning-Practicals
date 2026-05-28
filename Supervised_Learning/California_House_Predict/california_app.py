import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("Xgboost_model.pkl")


# Title
st.title("California Housing Price Prediction")
st.write("Enter housing details to predict **Median House Value**.")


# Input fields
MedInc = st.number_input("Median Income (in 10k USD)", min_value=0.0, max_value=20.0, step=0.1)
HouseAge = st.slider("House Age (years)", 0, 100, 20)
AveRooms = st.number_input("Average Rooms", min_value=0.5, max_value=20.0, step=0.1)
AveBedrms = st.number_input("Average Bedrooms", min_value=0.1, max_value=10.0, step=0.1)
Population = st.number_input("Population", min_value=1, max_value=50000, step=10)
AveOccup = st.number_input("Average Occupancy", min_value=0.5, max_value=10.0, step=0.1)
Latitude = st.number_input("Latitude", min_value=32.0, max_value=42.0, step=0.01)
Longitude = st.number_input("Longitude", min_value=-124.0, max_value=-114.0, step=0.01)


# Prediction
if st.button("Predict House Value"):
    features = np.array([[MedInc, HouseAge, AveRooms, AveBedrms, Population, AveOccup, Latitude, Longitude]])
    prediction = model.predict(features)[0]

    st.success(f"🏠 Predicted Median House Value: **${prediction*100000:.2f}**")