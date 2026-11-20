from typing import List, Optional, Protocol

from models.facility import Facility
from models.finland_weather import FinlandWeather
from models.location import Location
from models.weather import Weather


class GeocodingPort(Protocol):
    def get_location(self, city: str) -> Location:
        ...


class WeatherPort(Protocol):
    def get_weather(
        self, latitude: float, longitude: float, weather_date: str
    ) -> Optional[Weather]:
        ...


class CurrentWeatherPort(Protocol):
    def get_current_weather(self) -> FinlandWeather:
        ...


class FacilitySearchPort(Protocol):
    def get_facilities(
        self, city_code: int, activity_code: int
    ) -> List[Facility]:
        ...
