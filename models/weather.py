
class Weather:
    # Weather object definition 
    def __init__(
        self,
        date,
        temperature_max,
        temperature_min,
        wind_speed,
        precipitation,
        weather_code,
        hourly= None
    ):
        self.date = date
        self.temperature_max = temperature_max
        self.temperature_min = temperature_min
        self.wind_speed = wind_speed
        self.precipitation = precipitation
        self.weather_code = weather_code
        self.hourly = hourly or {}

    # class method for Weather object creation 
    @classmethod
    def from_open_meteo(cls,data,date):
            """Build the Weather of one day from an Open-Meteo forecast (a dict).
                Return None if the forecast has no entry for that specific date."""
            
            daily = data.get("daily") or {}
            dates = daily.get("time") or []
            # error handling 
            if date not in dates :
                return None
            
            # find the dates index as daily lists run parallely 
            index = dates.index(date);
            
            # helper function to get the value from a dict keey at the date index
            def value(key):
                values = daily.get(key) or []
                return values[index] if index < len(values) else None
            
            return cls(
                date= date,
                temperature_max=value("temperature_2m_max"),
                temperature_min=value("temperature_2m_min"),
                wind_speed=value("wind_speed_10m_max"),
                precipitation=value("precipitation_sum"),
                weather_code=value("weather_code"),
                hourly=data.get("hourly") or {}
                
            )