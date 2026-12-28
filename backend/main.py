
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home route
@app.get("/")
def home():
    return {"message": "Weather App API is running"}


# Convert weather codes into descriptions
def get_weather_description(code):

    weather_conditions = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        61: "Light Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Light Snow",
        80: "Rain Showers",
        95: "Thunderstorm"
    }

    return weather_conditions.get(code, "Unknown Weather")


# Weather route
@app.get("/weather")
def get_weather(city: str):

    # Step 1: Find city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    geo_response = requests.get(geo_url, params=geo_params)
    geo_data = geo_response.json()

    if "results" not in geo_data:
        return {"error": "City not found"}

    latitude = geo_data["results"][0]["latitude"]
    longitude = geo_data["results"][0]["longitude"]

    # Step 2: Get current weather and forecast
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,

        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "wind_speed_10m",
            "weather_code"
        ],

        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "weather_code"
        ],

        "forecast_days": 6
    }

    weather_response = requests.get(weather_url, params=weather_params)
    weather_data = weather_response.json()

    # Step 3: Prepare next five days' forecast
    forecast = weather_data["daily"]

    next_days = []

    for i in range(1, 6):

        next_days.append({
            "date": forecast["time"][i],
            "max_temperature": forecast["temperature_2m_max"][i],
            "min_temperature": forecast["temperature_2m_min"][i],
            "weather_code": forecast["weather_code"][i],
            "condition": get_weather_description(
                forecast["weather_code"][i]
            )
        })

    # Step 4: Return weather information
    return {
        "city": city,

        "temperature": weather_data["current"]["temperature_2m"],

        "humidity": weather_data["current"]["relative_humidity_2m"],

        "wind_speed": weather_data["current"]["wind_speed_10m"],

        "condition": get_weather_description(
            weather_data["current"]["weather_code"]
        ),

        "weather_code": weather_data["current"]["weather_code"],

        "forecast": next_days
    }
