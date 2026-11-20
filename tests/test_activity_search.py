from application.activity_search import (
    ActivitySearchResult,
    ActivitySearchService,
)
from controllers.activity_controller import ActivityController
from models.location import Location
from models.search_request import SearchRequest


class FakeSignal:
    def connect(self, callback):
        self.callback = callback


class FakeView:
    def __init__(self):
        self.search_requested = FakeSignal()
        self.errors = []
        self.results = []

    def get_city(self):
        return "Helsinki"

    def get_city_code(self):
        return 91

    def get_activity(self):
        return 123

    def get_weather_date(self):
        return "2026-11-19"

    def show_results(self, location, weather, facilities):
        self.results.append((location, weather, facilities))

    def show_error(self, message):
        self.errors.append(message)


class FakeActivitySearch:
    def __init__(self, result):
        self.result = result
        self.requests = []

    def search(self, request):
        self.requests.append(request)
        return self.result


class FakeGeocodingService:
    def __init__(self, location):
        self.location = location
        self.cities = []

    def get_location(self, city):
        self.cities.append(city)
        return self.location


class FakeWeatherService:
    def __init__(self):
        self.lookups = []

    def get_weather(self, latitude, longitude, weather_date):
        self.lookups.append((latitude, longitude, weather_date))
        return None


class FakeFacilityService:
    def __init__(self):
        self.lookups = []

    def get_facilities(self, city_code, activity_code):
        self.lookups.append((city_code, activity_code))
        return []


def test_activity_search_service_coordinates_injected_services():
    location = Location("Helsinki", 60.17, 24.94)
    geocoding = FakeGeocodingService(location)
    weather = FakeWeatherService()
    facilities = FakeFacilityService()
    service = ActivitySearchService(geocoding, weather, facilities)
    request = SearchRequest("Helsinki", 91, 123, "2026-11-19")

    result = service.search(request)

    assert result == ActivitySearchResult(location, None, [])
    assert geocoding.cities == ["Helsinki"]
    assert weather.lookups == [(60.17, 24.94, "2026-11-19")]
    assert facilities.lookups == [(91, 123)]


def test_activity_controller_delegates_search_and_displays_result():
    result = ActivitySearchResult(Location("Helsinki", 60.17, 24.94), None, [])
    use_case = FakeActivitySearch(result)
    view = FakeView()
    controller = ActivityController(use_case, view)

    controller.find_activities()

    assert use_case.requests == [
        SearchRequest("Helsinki", 91, 123, "2026-11-19")
    ]
    assert view.results == [(result.location, None, [])]
    assert view.errors == []
    assert view.search_requested.callback == controller.find_activities
