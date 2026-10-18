
import requests


class WeatherService:

    URL = "https://api.open-meteo.com/v1/forecast"

    def get_weather(self, latitude, longitude, weather_date):

        params = {
            "latitude": latitude,
            "longitude": longitude,

            # Daily weather information
            "daily": [
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_sum",
                "wind_speed_10m_max",
                "weather_code"
            ],

            # Hourly weather information for the chart
            "hourly": [
                "temperature_2m"
            ],

            # Request the selected date
            "start_date": weather_date,
            "end_date": weather_date,

            # Use the location's local time
            "timezone": "auto"
        }

        response = requests.get(
            self.URL,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        return response.json()
