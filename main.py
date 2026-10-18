
import sys
from PySide6.QtWidgets import QApplication

from views.weather_window import WeatherWindow
from services.geocoding_service import GeocodingService
from services.weather_service import WeatherService
from services.lipas_service import LipasService
from controllers.activity_controller import ActivityController


app = QApplication(sys.argv)

view = WeatherWindow()

geocoding_service = GeocodingService()
weather_service = WeatherService()
lipas_service = LipasService()

controller = ActivityController(
    geocoding_service,
    weather_service,
    lipas_service,
    view
)
"""
#Test of results 
data= lipas_service.get_facilities(837,113 )
print(data)
"""
view.find_button.clicked.connect(controller.find_activities)

view.show()

sys.exit(app.exec())
