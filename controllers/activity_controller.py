
from models.facility import Facility
from models.location import Location
from models.weather import Weather


class ActivityController:

    def __init__(
        self,
        geocoding_service,
        weather_service,
        lipas_service,
        view
    ):
        self.geocoding_service = geocoding_service
        self.weather_service = weather_service
        self.lipas_service = lipas_service
        self.view = view

    def find_activities(self):
        try:
            city = self.view.get_city()
            city_code = self.view.get_city_code()
            activity_code = self.view.get_activity()
            weather_date = self.view.get_weather_date()

            if city_code is None:
                raise ValueError("Please select a municipality.")

            if activity_code is None:
                raise ValueError("Please select a facility type.")

            # 1. Convert geocoding response into a Location model
            location_data = self.geocoding_service.get_coordinates(city)

            location = Location(
                location_data["name"],
                location_data["latitude"],
                location_data["longitude"]
            )

            # 2. Get weather data from the API
            weather_data = self.weather_service.get_weather(
                location.latitude,
                location.longitude,
                weather_date
            )

            daily = weather_data.get("daily", {})
            dates = daily.get("time", [])

            weather = None

            # Create a Weather model only if the selected date exists
            if weather_date in dates:
                index = dates.index(weather_date)

                def get_value(key):
                    values = daily.get(key, [])
                    return values[index] if index < len(values) else None

                weather = Weather(
                    date=weather_date,
                    temperature_max=get_value("temperature_2m_max"),
                    temperature_min=get_value("temperature_2m_min"),
                    wind_speed=get_value("wind_speed_10m_max"),
                    precipitation=get_value("precipitation_sum"),
                    weather_code=get_value("weather_code"),
                    hourly=weather_data.get("hourly", {})
                )

            # 3. Get facilities from LIPAS
            facilities_data = self.lipas_service.get_facilities(
                city_code,
                activity_code
            )

            facilities = []

            for item in facilities_data or []:
                if not isinstance(item, dict):
                    continue

                # Keep the original API response so the map can
                # display the full facility details.
                facility = Facility(
                    name=item.get("name", "Unnamed facility"),
                    latitude=None,
                    longitude=None,
                    facility_type=item.get("type", {}).get("type-code"),
                    raw_data=item
                )

                facilities.append(facility)

            # 4. Send models to the view
            self.view.show_results(
                location,
                weather,
                facilities
            )

        except Exception as error:
            self.view.show_error(str(error))
