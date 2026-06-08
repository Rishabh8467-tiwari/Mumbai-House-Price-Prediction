import streamlit as st
import pickle
import json
import pandas as pd
# Load model
model = pickle.load(open("mumbai_houses_price_prediction.pickle", "rb"))

# Load feature columns
with open("columns.json", "r") as f:
    data = json.load(f)

feature_columns = data["data_columns"]

st.title("🏠 House Price Prediction")

# User Inputs
area = st.number_input("Area (sq ft)", min_value=100)
bath = st.number_input("Bathrooms", min_value=1)
bhk = st.number_input("BHK", min_value=1)

locations = feature_columns[3:]
location = st.selectbox("Location", locations)

if st.button("Predict Price"):

    x = [0] * len(feature_columns)

    x[0] = area
    x[1] = bath
    x[2] = bhk

    if location in feature_columns:
        loc_index = feature_columns.index(location)
        x[loc_index] = 1

    prediction = model.predict([x])[0]

    st.success(f"Estimated Price: ₹ {prediction:.2f} Lakhs")