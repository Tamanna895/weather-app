import os
from pathlib import Path

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .models import WeatherQuery, WeatherResponse

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not OPENWEATHER_API_KEY:
    raise RuntimeError("Missing OPENWEATHER_API_KEY in .env")

app = FastAPI(title="Weather Website API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/weather", response_model=WeatherResponse)
def get_weather(city: str):
    if not city:
        raise HTTPException(status_code=400, detail="City parameter is required")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",
    }
    response = requests.get(url, params=params, timeout=10)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.json().get("message", "Failed to fetch weather"))

    data = response.json()
    weather = data["weather"][0]
    main = data["main"]
    wind = data["wind"]

    return WeatherResponse(
        city=f"{data['name']}, {data['sys']['country']}",
        description=weather["description"].title(),
        temperature_celsius=main["temp"],
        humidity=main["humidity"],
        wind_speed=wind.get("speed", 0.0),
        icon=f"https://openweathermap.org/img/wn/{weather['icon']}@2x.png",
    )

app.mount("/", StaticFiles(directory=BASE_DIR / "static", html=True), name="static")
