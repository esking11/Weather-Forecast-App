import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_data(place, forecast_days=None, kind=None):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()
    filtered_data = data['list']
# LEN(DATA['LIST] = 40 -> 40 values for 5 days (8 values for 24 hours)
    number_lectures = 8 * forecast_days
    filtered_data = filtered_data[0:number_lectures]
    if kind == "Temperature":
        filtered_data = [item['main']['temp'] for item in filtered_data]
    if kind == "Sky":
        # 'weather' es una lista con diccionarios dentro.
        # Nos interesa el diccionario 1 (indice [0])
        # Dentro del diccionario 0 el cielo está en 'main'
        filtered_data = [item['weather'][0]['main'] for item in filtered_data]

    return filtered_data

if __name__ == "__main__":
    print(get_data(place="Tokyo", forecast_days=3, kind="Sky"))