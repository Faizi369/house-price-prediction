import streamlit as st
import pickle
import pandas as pd

with open('house_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("🏠 House Price Prediction")
st.write("Enter your house details below and get an estimated price instantly.")

MedInc = st.slider("Median Income", 0.5, 15.0, 3.5)
HouseAge = st.slider("House Age (Years)", 1, 52, 25)
AveRooms = st.slider("Average Rooms", 1.0, 10.0, 5.0)
AveBedrms = st.slider("Average Bedrooms", 1.0, 5.0, 1.0)
Population = st.number_input("Population in Area", 100, 35000, 1500)
AveOccup = st.slider("Average Occupants", 1.0, 6.0, 3.0)
Latitude = st.slider("Latitude", 32.0, 42.0, 34.0)
Longitude = st.slider("Longitude", -124.0, -114.0, -118.0)

if st.button("Predict Price"):
    data = pd.DataFrame([[MedInc, HouseAge, AveRooms, AveBedrms, Population, AveOccup, Latitude, Longitude]], columns=['MedInc','HouseAge','AveRooms','AveBedrms','Population','AveOccup','Latitude','Longitude'])
    price = model.predict(data)[0] * 100000
    st.success(f"Estimated House Price: ${price:,.0f}")
    st.balloons()
