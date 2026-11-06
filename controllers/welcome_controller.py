import logging
from datetime import datetime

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

    def __init__(self, weather_service, view, clock=datetime.now):
        self.weather_service = weather_service
        self.view = view
        self.clock = clock   # a parameter so a test can fake the time

    def load(self):
        print("Welcome: loading...")          # DEBUG
        try:
            weather = self.weather_service.get_current_weather()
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