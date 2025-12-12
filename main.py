import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from backend import get_data


# Display of the web
st.title("Weather Forecast for the Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the number of days you would like to forecast")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))

st.subheader(f"{option} for the next {days} days in {place}")

if place:
    # Get the temperature/sky data
    filtered_data = get_data(place, days)

    if option == "Temperature":
        temperatures = [item['main']['temp'] for item in filtered_data]
        dates = [item['dt_txt'] for item in filtered_data]
        #Create temperature plot
        #temp_c = [(t-273.15) for t in temperatures]
        figure = px.line(x=dates, y=temperatures,
                         labels={"x": "Date", "y": "Temperature (ºC)"})
        st.plotly_chart(figure)

    if option == "Sky":
        images = {"Clear":"images/clear.png", "Clouds":"images/cloud.png",
                  "Rain":"images/rain.png", "Snow":"images/snow.png"}
        # 'weather' es una lista con diccionarios dentro.
        # Nos interesa el diccionario 1 (indice [0])
        # Dentro del diccionario 0 el cielo está en 'main'
        sky_conditions = [item['weather'][0]['main'] for item in filtered_data]
        dates = [item['dt_txt'] for item in filtered_data]
        image_paths = [images[item] for item in sky_conditions]
        st.image(image_paths, width=115, caption=dates)
