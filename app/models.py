from pydantic import BaseModel

class WeatherQuery(BaseModel):
    city: str

class WeatherResponse(BaseModel):
    city: str
    description: str
    temperature_celsius: float
    humidity: int
    wind_speed: float
    icon: str
