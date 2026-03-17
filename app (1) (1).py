import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("bus_delay_model.pkl")

st.title("🚌 Bus Delay Prediction")

# ---------------------------
# Numerical Inputs
# ---------------------------
distance = st.number_input("Distance (km)", min_value=0.0)
departure_hour = st.slider("Departure Hour", 0, 23)
day_of_week = st.slider("Day of Week (0=Mon, 6=Sun)", 0, 6)
stops = st.number_input("Number of Stops", min_value=0)

# ---------------------------
# Categorical Inputs
# ---------------------------
traffic = st.selectbox("Traffic Level", ["Low", "Medium", "High"])
weather = st.selectbox("Weather", ["Clear", "Rain", "Fog"])
route = st.selectbox("Route Type", ["Urban", "Rural"])

# ---------------------------
# Manual Dummy Encoding
# (Same as pd.get_dummies(drop_first=True))
# ---------------------------

# Traffic
traffic_medium = 1 if traffic == "Medium" else 0
traffic_high = 1 if traffic == "High" else 0

# Weather
weather_rain = 1 if weather == "Rain" else 0
weather_fog = 1 if weather == "Fog" else 0

# Route
route_rural = 1 if route == "Rural" else 0

# ---------------------------
# Create Is_Peak_Hour Feature
# ---------------------------
if (8 <= departure_hour <= 10) or (17 <= departure_hour <= 19):
    is_peak_hour = 1
else:
    is_peak_hour = 0


# ---------------------------
# Prediction
# ---------------------------
if st.button("Predict Delay"):

    input_data = np.array([[
        distance,
        departure_hour,
        day_of_week,
        stops,
        is_peak_hour,     # ✅ Added here
        traffic_medium,
        traffic_high,
        weather_rain,
        weather_fog,
        route_rural
    ]])

    prediction = model.predict(input_data)

    st.success(f"Predicted Delay: {round(prediction[0], 2)} minutes")