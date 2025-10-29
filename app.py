import streamlit as st
import pandas as pd
import joblib
import os
from datetime import timedelta

model = joblib.load("../model_store/fmcg_model.pkl")
st.title("📈 FMCG Demand Forecasting")

start_date = st.date_input("Select forecast start date:")
days = st.number_input("Enter number of days to forecast:", min_value=1, max_value=365, value=30)

if st.button("Generate Forecast"):
    forecast = model.forecast(steps=days)
    future_dates = pd.date_range(start=start_date, periods=days)
    forecast_df = pd.DataFrame({"Date": future_dates, "Forecasted Sales": forecast})
    
    st.write("### 📈 Forecasted Sales")
    st.dataframe(forecast_df)
    st.line_chart(forecast_df.set_index("Date"))