from models.weather import Weather
from services.base_service import ApiService



class WeatherService(ApiService):

    URL = "https://api.open-meteo.com/v1/forecast"

    # return the weather for the users input date , or None if there is no data available for it 
    def get_weather( self,latitude, longitude, weather_date):
        data = self._get_json(self.URL, {
            "latitude":latitude,
            "longitude":longitude,
            
            #daily weather information 
            "daily":[
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_sum",
                "wind_speed_10m_max",
                "weather_code"
                ],
            
            #hourly weather information for the weather chart
             "hourly": [
                "temperature_2m"
            ],
            
            # Request the selected date
            "start_date": weather_date,
            "end_date": weather_date,

            # Use the location's local time
            "timezone": "auto"  
            
        })


        return Weather.from_open_meteo(data,weather_date)