from dataclasses import dataclass
from typing import List, Optional, Protocol

from models.facility import Facility
from models.location import Location
from models.search_request import SearchRequest
from models.weather import Weather


class GeocodingPort(Protocol):
    def get_location(self, city: str) -> Location:
        ...


class WeatherPort(Protocol):
    def get_weather(
        self, latitude: float, longitude: float, weather_date: str
    ) -> Optional[Weather]:
        ...


class FacilitySearchPort(Protocol):
    def get_facilities(
        self, city_code: int, activity_code: int
    ) -> List[Facility]:
        ...


@dataclass(frozen=True)
class ActivitySearchResult:
    location: Location
    weather: Optional[Weather]
    facilities: List[Facility]


class ActivitySearch(Protocol):
    def search(self, request: SearchRequest) -> ActivitySearchResult:
        ...


class ActivitySearchService:
    """Coordinates the services needed to fulfill an activity search."""

    def __init__(
        self,
        geocoding_service: GeocodingPort,
        weather_service: WeatherPort,
        facility_service: FacilitySearchPort,
    ):
        self.geocoding_service = geocoding_service
        self.weather_service = weather_service
        self.facility_service = facility_service

    def search(self, request: SearchRequest) -> ActivitySearchResult:
        location = self.geocoding_service.get_location(request.city)
        weather = self.weather_service.get_weather(
            location.latitude,
            location.longitude,
            request.date,
        )
        facilities = self.facility_service.get_facilities(
            request.city_code,
            request.activity_code,
        )
        return ActivitySearchResult(location, weather, facilities)
