
import requests

from data.finland_cities import FINLAND_CITIES
from models.finland_weather import FinlandWeather
from models.weather import Weather


class WeatherService:

    URL = "https://api.open-meteo.com/v1/forecast"
    TIMEOUT = 20

    def _get_json(self, params):
        response = requests.get(
            self.URL,
            params=params,
            timeout=self.TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    def get_current_weather(self):
        data = self._get_json({
            "latitude": ",".join(
                str(lat) for _, lat, _ in FINLAND_CITIES
            ),
            "longitude": ",".join(
                str(lon) for _, _, lon in FINLAND_CITIES
            ),
            "current": "temperature_2m,precipitation,weather_code",
            "timezone": "auto"
        })

        return FinlandWeather.from_open_meteo(data)

    def get_weather(self, latitude, longitude, weather_date):
        data = self._get_json({
            "latitude": latitude,
            "longitude": longitude,
            "daily": [
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_sum",
                "wind_speed_10m_max",
                "weather_code"
            ],
            "hourly": ["temperature_2m"],
            "start_date": weather_date,
            "end_date": weather_date,
            "timezone": "auto"
        })

        return Weather.from_open_meteo(data, weather_date)
