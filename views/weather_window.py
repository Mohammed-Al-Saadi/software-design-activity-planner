
from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QVBoxLayout,
    QFormLayout,
    QComboBox,
    QGroupBox,
    QScrollArea,
    QDateEdit,
)
from PySide6.QtWidgets import QLabel
from data.municipalities import MUNICIPALITIES
from data.facility_types import FACILITY_TYPES
from views.weather_view import WeatherView
from views.map_widget import MapWidget


class WeatherWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Finnish Outdoor Activity Planner")
        self.resize(1280, 960)

        self.create_inputs()
        self.create_layout()

    def create_inputs(self):
        # Municipality dropdown
        self.city_input = QComboBox()
        self.city_input.addItem("Select municipality", None)

        for name, code in MUNICIPALITIES:
            self.city_input.addItem(name, code)

        # Facility type dropdown
        self.activity_input = QComboBox()
        self.activity_input.addItem("Select facility type", None)

        for name, code in FACILITY_TYPES:
            self.activity_input.addItem(name, code)

        # Weather date
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDisplayFormat("dd.MM.yyyy")
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setMinimumDate(QDate.currentDate())
        self.date_input.setMaximumDate(
            QDate.currentDate().addDays(15)
        )

        # Search button
        self.find_button = QPushButton("Find activities")


    def create_layout(self):

        layout = QVBoxLayout(self)

        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        content = QWidget()
        content_layout = QVBoxLayout(content)

        # Search form
        search_group = QGroupBox("Plan your activity")
        form = QFormLayout(search_group)

        form.addRow("Municipality:", self.city_input)
        form.addRow("Facility type:", self.activity_input)
        form.addRow("Weather date:", self.date_input)
        form.addRow(self.find_button)

        # Message for missing data
        self.no_data_label = QLabel()
        self.no_data_label.setWordWrap(True)
        self.no_data_label.hide()

        # Weather section
        self.weather_view = WeatherView()
        self.weather_view.hide()

        # Create the map BEFORE adding it to the layout
        self.map = MapWidget()

        self.map_group = QGroupBox("Nearby Facilities")
        map_layout = QVBoxLayout(self.map_group)
        map_layout.addWidget(self.map)

        self.map.setMinimumHeight(450)
        self.map_group.hide()

        # Add widgets after creating them
        content_layout.addWidget(search_group)
        content_layout.addWidget(self.no_data_label)
        content_layout.addWidget(self.weather_view)
        content_layout.addWidget(self.map_group)

        content_layout.addStretch()

        scroll.setWidget(content)
        layout.addWidget(scroll)

    # Selected municipality name
    def get_city(self):
        return self.city_input.currentText()

    # Selected municipality code
    def get_city_code(self):
        return self.city_input.currentData()

    # Selected LIPAS facility type code
    def get_activity(self):
        return self.activity_input.currentData()

    # Selected weather date
    def get_weather_date(self):
        return self.date_input.date().toString("yyyy-MM-dd")


    def show_results(self, location, weather, facilities):

        # Hide previous results before displaying new ones
        self.weather_view.hide()
        self.map_group.hide()
        self.no_data_label.hide()

        # Display weather if a Weather model exists
        if weather is not None:
            self.weather_view.update_weather(
                weather.temperature_max,
                weather.temperature_min,
                weather.wind_speed,
                weather.precipitation
            )

            self.weather_view.weather_result.setText(
                f"{location.name} · {weather.date}"
            )

            self.weather_view.show_temperature_chart(
                weather.hourly,
                weather.date
            )

            self.weather_view.show()

        # Display the map if facilities exist
        if facilities:
            self.map.show_activities(
                location.latitude,
                location.longitude,
                facilities
            )
            self.map_group.show()

        # Display messages for missing data
        messages = []

        if weather is None:
            messages.append(
                f"No weather data available for {location.name}."
            )

        if not facilities:
            messages.append("No facilities found for your selection.")

        if messages:
            self.no_data_label.setText("\n".join(messages))
            self.no_data_label.show()

    def show_error(self, message):
        from PySide6.QtWidgets import QMessageBox

        QMessageBox.critical(
            self,
            "Error",
            str(message),
        )
