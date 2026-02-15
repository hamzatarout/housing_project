# Streamlit App for House Price Prediction
import streamlit as st
import pandas as pd
import pickle

# Load the final pipeline
with open("model/final_pipeline.pkl", "rb") as f:
    model = pickle.load(f)

# App title
st.title("House Price Prediction")

st.write("""
Enter the features of the house to predict its sale price.
""")

# User input (example features)
OverallQual = st.slider("Overall Quality (1-10)", 1, 10, 5)
GrLivArea = st.number_input("Above ground living area (sq ft)", 200, 6000, 1500)
GarageCars = st.slider("Number of Garage Cars", 0, 4, 1)
TotalBsmtSF = st.number_input("Total Basement Area (sq ft)", 0, 4000, 800)
FullBath = st.slider("Number of Full Bathrooms", 0, 4, 2)
YearBuilt = st.number_input("Year Built", 1870, 2020, 2000)

# Create input dataframe for prediction
input_data = pd.DataFrame({
    'OverallQual': [OverallQual],
    'GrLivArea': [GrLivArea],
    'GarageCars': [GarageCars],
    'TotalBsmtSF': [TotalBsmtSF],
    'FullBath': [FullBath],
    'YearBuilt': [YearBuilt]
})

# Prediction button
if st.button("Predict Price"):
    price_pred = model.predict(input_data)
    st.success(f"Estimated House Price: ${price_pred[0]:,.0f}")
