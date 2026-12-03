
import streamlit as st
import pandas as pd
import joblib

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

bundle = load_model()
model = bundle["model"]

st.set_page_config(page_title="House Price Predictor", page_icon="🏠")
st.title("🏠 Real Estate Price Predictor")
st.write("Enter housing details to estimate median house value.")

c1, c2 = st.columns(2)

with c1:
    income = st.slider("Median Income", 0.5, 15.0, 5.0)
    age = st.slider("House Age", 1.0, 52.0, 20.0)
    rooms = st.slider("Average Rooms", 1.0, 15.0, 5.0)
    bedrooms = st.slider("Average Bedrooms", 0.5, 5.0, 1.0)

with c2:
    population = st.slider("Population", 3, 35000, 1000)
    occupancy = st.slider("Average Occupancy", 1.0, 10.0, 3.0)
    latitude = st.slider("Latitude", 32.5, 42.0, 34.05)
    longitude = st.slider("Longitude", -124.5, -114.0, -118.25)

if st.button("Predict Property Price", type="primary"):
    inputs = pd.DataFrame([[
        income, age, rooms, bedrooms,
        population, occupancy, latitude, longitude
    ]], columns=bundle["feature_names"])

    prediction = model.predict(inputs)[0]
    price = prediction * 100000

    st.success("Prediction completed!")
    st.metric("Estimated Median House Value", f"${price:,.2f}")
    st.caption("Estimate based on California Housing dataset features.")
