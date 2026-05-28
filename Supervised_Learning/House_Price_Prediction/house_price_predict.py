import streamlit as st
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Load trained model and feature names
model = joblib.load("random_forest_model.pk")
model_columns = joblib.load("model_columns.pk")  # Ensure you saved this during training

# Set Streamlit page config
st.set_page_config(page_title="California House Price Predictor", layout="centered")
st.title("🏠 California House Price Prediction")

st.markdown("Enter the details below to predict the **median house value** in California:")

# Input Fields
longitude = st.number_input("📍 Longitude", value=-118.5)
latitude = st.number_input("📍 Latitude", value=34.2)
housing_median_age = st.number_input("🏘 Housing Median Age", value=30)
total_rooms = st.number_input("🏠 Total Rooms", value=3000)
total_bedrooms = st.number_input("🛏 Total Bedrooms", value=500)
population = st.number_input("👥 Population", value=1000)
households = st.number_input("👪 Households", value=400)
median_income = st.number_input("💰 Median Income", value=3.0)
ocean_proximity = st.selectbox("🌊 Ocean Proximity", ['<1H OCEAN', 'INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN'])

# Feature Engineering
total_rooms_log = np.log(total_rooms + 1)
total_bedrooms_log = np.log(total_bedrooms + 1)
population_log = np.log(population + 1)
households_log = np.log(households + 1)
bedroom_ratio = total_bedrooms_log / total_rooms_log
household_rooms = total_rooms_log / households_log

# One-hot encoding
ocean_cols = ['<1H OCEAN', 'INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN']
ocean_features = {cat: 1 if ocean_proximity == cat else 0 for cat in ocean_cols}

# Create input DataFrame
input_data = {
    'longitude': [longitude],
    'latitude': [latitude],
    'housing_median_age': [housing_median_age],
    'total_rooms': [total_rooms_log],
    'total_bedrooms': [total_bedrooms_log],
    'population': [population_log],
    'households': [households_log],
    'median_income': [median_income],
    'bedroom_ratio': [bedroom_ratio],
    'household_rooms': [household_rooms],
    **{col: [ocean_features[col]] for col in ocean_cols}
}

input_df = pd.DataFrame(input_data)

# Reorder to match model
for col in model_columns:
    if col not in input_df.columns:
        input_df[col] = 0
input_df = input_df[model_columns]

# Predict Button
if st.button("📈 Predict House Price"):
    prediction = model.predict(input_df)[0]
    st.success(f"🏡 **Predicted Median House Value:** ${prediction:,.2f}")

# Evaluation Metrics
if st.checkbox("📊 Show Evaluation on Test Data"):
    test_data = pd.read_csv("housing.csv").dropna()
    test_data = test_data.sample(frac=0.2, random_state=42)

    # Apply same transformations
    test_data['total_rooms'] = np.log(test_data['total_rooms'] + 1)
    test_data['total_bedrooms'] = np.log(test_data['total_bedrooms'] + 1)
    test_data['population'] = np.log(test_data['population'] + 1)
    test_data['households'] = np.log(test_data['households'] + 1)
    test_data['bedroom_ratio'] = test_data['total_bedrooms'] / test_data['total_rooms']
    test_data['household_rooms'] = test_data['total_rooms'] / test_data['households']

    # One-hot encode
    test_data = test_data.join(pd.get_dummies(test_data['ocean_proximity']))
    test_data.drop(['ocean_proximity'], axis=1, inplace=True)

    # Add missing dummy cols
    for col in ocean_cols:
        if col not in test_data.columns:
            test_data[col] = 0

    x_test = test_data.drop(['median_house_value'], axis=1)
    y_test = test_data['median_house_value']

    # Match model columns
    for col in model_columns:
        if col not in x_test.columns:
            x_test[col] = 0
    x_test = x_test[model_columns]

    # Predict and Evaluate
    y_pred = model.predict(x_test)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred)

    st.write(f"📌 **Mean Absolute Error (MAE):** ${mae:,.2f}")
    st.write(f"📌 **Root Mean Squared Error (RMSE):** ${rmse:,.2f}")

    # Scatter Plot
    fig, ax = plt.subplots()
    ax.scatter(y_test, y_pred, alpha=0.4)
    ax.set_xlabel("Actual Prices")
    ax.set_ylabel("Predicted Prices")
    ax.set_title("Actual vs Predicted House Prices")
    st.pyplot(fig)
