import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


st.title("Weather Forecast for the Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of days you would like to forecast")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))

st.subheader(f"{option} for the next {days} days in {place}")
def get_data(days):
    dates = ["2025-24-10", "2025-25-10", "2025-26-10"]
    temperatures = [10,11,15]
    temperatures = [days * i for i in temperatures]
    return dates, temperatures

d, t = get_data(days)

figure = px.line(x=d, y=t,
                 labels={"x": "Date", "y": "Temperature"})
st.plotly_chart(figure)

