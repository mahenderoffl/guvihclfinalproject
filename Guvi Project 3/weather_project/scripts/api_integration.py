import requests
import pandas as pd

def fetch_openweathermap(city, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    resp = requests.get(url)
    data = resp.json()
    return {
        "City": city,
        "Temp": data["main"]["temp"],
        "Humidity": data["main"]["humidity"],
        "Date": pd.Timestamp.now().strftime("%Y-%m-%d"),
        "Latitude": data["coord"]["lat"] if "coord" in data and "lat" in data["coord"] else None,
        "Longitude": data["coord"]["lon"] if "coord" in data and "lon" in data["coord"] else None
    }
