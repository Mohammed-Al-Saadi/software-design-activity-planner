from application.activity_search import ActivitySearch
from models.search_request import SearchRequest


class ActivityController:
    """Connects the search UI to the activity-search use case."""

    def __init__(self, activity_search: ActivitySearch, view):
        self.activity_search = activity_search
        self.view = view

        self.view.search_requested.connect(self.find_activities)

    def find_activities(self):
        try:
            request = self._read_request()
            result = self.activity_search.search(request)
            self.view.show_results(
                result.location,
                result.weather,
                result.facilities,
            )
        except Exception as error:
            self.view.show_error(str(error))

    def _read_request(self):
        city_code = self.view.get_city_code()
        activity_code = self.view.get_activity()

        if city_code is None:
            raise ValueError("Please select your desired City.")

        if activity_code is None:
            raise ValueError("Please select your desired activity.")

        return SearchRequest(
            city=self.view.get_city(),
            city_code=city_code,
            activity_code=activity_code,
            date=self.view.get_weather_date(),
        )