from models.location import Location
from services.base_service import ApiService


class GeocodingService (ApiService):

    URL = "https://geocoding-api.open-meteo.com/v1/search"

    def get_location(self, city):
        """Turn a city name into a Location (name + coordinates)."""
        data = self._get_json(self.URL,{
            "name": city,
            "count" :1,
            "language":"en",
            "format" :"json"
        })
        
        
        results = data.get("results",[])
        
        # error handling if the city is not found 
        if not results:
            raise ValueError("City Not Found")
        
        return Location.from_geocoding(results[0])
        
        
        
    