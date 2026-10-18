
import requests


class LipasService:

    def get_facilities(self, city_code, activity_code):

        url = "https://api.lipas.fi/v2/sports-sites"

        params = {
            "city-codes": city_code,
            "type-codes": activity_code,
            "page": 1,
            "page-size": 15
            
        }

        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()

        return response.json().get("items", [])
