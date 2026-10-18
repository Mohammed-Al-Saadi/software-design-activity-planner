import requests


class GeocodingService:

    URL = "https://geocoding-api.open-meteo.com/v1/search"

    def get_coordinates(self, city):

        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        response = requests.get(
            self.URL,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        results = response.json().get("results", [])

        if not results:
            raise ValueError("City not found")

        location = results[0]

        return {
            "name": location["name"],
            "latitude": location["latitude"],
            "longitude": location["longitude"]
        }