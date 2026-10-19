import sys

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from controllers.activity_controller import ActivityController
from controllers.welcome_controller import WelcomeController
from services.finland_weather_service import FinlandWeatherService
from services.geocoding_service import GeocodingService
from services.lipas_service import LipasService
from services.weather_service import WeatherService
from views.main_window import MainWindow


def build_app():
    """The only place that creates the objects and plugs them together."""
    window = MainWindow()

    controller = ActivityController(
        GeocodingService(),
        WeatherService(),
        LipasService(),
        window
    )

    welcome = WelcomeController(FinlandWeatherService(), window)

    return window, controller, welcome


def main():
    app = QApplication(sys.argv)

    # Keep 'controller' in a variable: if nothing holds it, Python deletes
    # it and the button stops working.
    window, controller, welcome = build_app()

    window.show()

    # Load the welcome box AFTER the window is on screen, so the window
    # appears at once even if the network is slow.
    QTimer.singleShot(0, welcome.load)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()