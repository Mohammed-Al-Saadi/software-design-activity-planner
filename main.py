
import sys

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from application.activity_search import ActivitySearchService
from controllers.activity_controller import ActivityController
from controllers.welcome_controller import WelcomeController
from services.geocoding_service import GeocodingService
from services.lipas_service import LipasService
from services.weather_service import WeatherService
from views.main_window import MainWindow


def build_app():
    """Create the objects and connect them together."""
    window = MainWindow()

    weather_service = WeatherService()

    activity_search = ActivitySearchService(
        GeocodingService(),
        weather_service,
        LipasService(),
    )
    controller = ActivityController(activity_search, window)

    welcome = WelcomeController(weather_service, window)

    return window, controller, welcome


def main():
    app = QApplication(sys.argv)

    # Keep references to the controllers so they remain alive.
    window, controller, welcome = build_app()

    window.show()

    # Load the welcome box after the window appears.
    QTimer.singleShot(0, welcome.load)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
