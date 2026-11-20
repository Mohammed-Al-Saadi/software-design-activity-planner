import logging
from datetime import datetime

from application.ports import CurrentWeatherPort
from data.activity_suggestions import suggest_activities

logger= logging.getLogger(__name__);

def greeting_for_hour(hour):
    if hour < 12:
        return "Good morning"
    if hour < 18:
        return "Good afternoon"
    return "Good evening"


class WelcomeController:
    """Fills the welcome box when the app starts."""

    def __init__(
        self,
        current_weather_provider: CurrentWeatherPort,
        view,
        clock=datetime.now,
    ):
        self.current_weather_provider = current_weather_provider
        self.view = view
        self.clock = clock   # a parameter so a test can fake the time

    def load(self):
        print("Welcome: loading...")          # DEBUG
        try:
            weather = self.current_weather_provider.get_current_weather()
        except Exception as error:
            ##if Welcome box fails log the reasoning 
            logger.warning("Welcome box not shown: %s", error)           
            return

        suggestions = suggest_activities(
            weather.temperature, weather.precipitation
        )

        print("Welcome: got", weather.temperature, "°C")   # DEBUG
        self.view.show_welcome(
            greeting_for_hour(self.clock().hour),
            weather,
            suggestions
        )