from data.finland_cities import FINLAND_CITIES
from models.finland_weather import FinlandWeather
from services.base_service import ApiService

class FinlandWeatherService(ApiService):
    
    URL ="https://api.open-meteo.com/v1/forecast"
    
    TIMEOUT= 10
    #return the average weather from the 7 cities 
    def get_current_weather(self):
       data= self._get_json(self.URL,{
          "latitude": ",".join(str(lat) for _, lat, _ in FINLAND_CITIES),
            "longitude": ",".join(str(lon) for _, _, lon in FINLAND_CITIES),
            "current": "temperature_2m,precipitation,weather_code",
            "timezone": "auto" 
       }) 
       
       return FinlandWeather.from_open_meteo(data) 