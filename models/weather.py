
class Weather:

    def __init__(
        self,
        date,
        temperature_max,
        temperature_min,
        wind_speed,
        precipitation,
        weather_code,
        hourly=None
    ):
        self.date = date
        self.temperature_max = temperature_max
        self.temperature_min = temperature_min
        self.wind_speed = wind_speed
        self.precipitation = precipitation
        self.weather_code = weather_code
        self.hourly = hourly or {}
