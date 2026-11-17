from PySide6.QtCore import QDate, Signal
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDateEdit,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from data.facility_types import FACILITY_TYPES
from data.municipalities import MUNICIPALITIES
from services.facility_filter import apply_filter
from views.filter_panel import FilterPanel
from views.map_widget import MapWidget
from views.styles import STYLESHEET
from views.weather_view import WeatherView
from views.welcome_banner import WelcomeBanner

MAX_FORECAST_DAYS = 15
MAP_MIN_HEIGHT = 450
SEARCH_TEXT = "Find activities"
LOADING_TEXT = "Loading..."


class MainWindow(QWidget):

    # Observer pattern: the window announces this when the user
    # asks for a search. It does not know who is listening.
    search_requested = Signal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Finnish Outdoor Activity Planner")
        self.resize(1280, 960)
        self.setStyleSheet(STYLESHEET)

        # The facilities of the last search (before filtering) and the
        # coordinates of the searched city (used to sort by distance)
        self._facilities = []
        self._center = None

        self._create_inputs()
        self._create_result_widgets()
        self._build_layout()

    # ---------- construction ----------

    def _create_inputs(self):
        self.city_input = self._make_combo(
            "Select your desired location", MUNICIPALITIES
        )
        self.activity_input = self._make_combo(
            "Select an activity type", FACILITY_TYPES
        )
        # Clear the message once the user chooses another activity
        self.activity_input.currentIndexChanged.connect(self._clear_message)

        today = QDate.currentDate()
        self.date_input = QDateEdit(today)
        self.date_input.setCalendarPopup(True)
        self.date_input.setDisplayFormat("dd.MM.yyyy")
        self.date_input.setDateRange(today, today.addDays(MAX_FORECAST_DAYS))

        self.find_button = QPushButton(SEARCH_TEXT)
        self.find_button.clicked.connect(self._on_find_clicked)

    def _create_result_widgets(self):
        self.welcome_banner = WelcomeBanner()
        self.welcome_banner.activity_chosen.connect(self.select_activity)

        self.no_data_label = QLabel()
        self.no_data_label.setObjectName("noDataLabel")
        self.no_data_label.setWordWrap(True)
        self.no_data_label.hide()

        self.weather_view = WeatherView()
        self.weather_view.hide()

        self.filter_panel = FilterPanel()
        self.filter_panel.filter_changed.connect(self.show_filtered)

        self.map = MapWidget()
        self.map.setMinimumHeight(MAP_MIN_HEIGHT)

        self.map_group = QGroupBox("Nearby Activities")
        QVBoxLayout(self.map_group).addWidget(self.map)
        self.map_group.hide()

    def _build_layout(self):
        content = QWidget()
        content.setObjectName("scrollContent")
        content.setAutoFillBackground(True)

        content_layout = QVBoxLayout(content)
        for widget in (
            self.welcome_banner,
            self._build_search_group(),
            self.no_data_label,
            self.weather_view,
            self.filter_panel,
            self.map_group,
        ):
            content_layout.addWidget(widget)
        content_layout.addStretch()

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(content)

        QVBoxLayout(self).addWidget(scroll)

    def _build_search_group(self):
        group = QGroupBox("Plan your activity")
        layout = QVBoxLayout(group)
        layout.setSpacing(18)

        # City and activity side by side
        row = QHBoxLayout()
        row.setSpacing(20)
        row.addLayout(self._labeled("City:", self.city_input), 1)
        row.addLayout(self._labeled("Activity:", self.activity_input), 1)

        layout.addLayout(row)
        layout.addLayout(self._labeled("Date:", self.date_input))
        layout.addWidget(self.find_button)
        return group

    # ---------- small factories ----------

    @staticmethod
    def _make_combo(placeholder, items):
        combo = QComboBox()
        combo.addItem(placeholder, None)
        for name, code in items:
            combo.addItem(name, code)
        return combo

    @staticmethod
    def _labeled(text, widget):
        layout = QVBoxLayout()
        layout.setSpacing(8)

        label = QLabel(text)
        label.setObjectName("fieldLabel")

        layout.addWidget(label)
        layout.addWidget(widget)
        return layout

    # ---------- public API (used by the controller) ----------

    def get_city(self):
        """Selected municipality name."""
        return self.city_input.currentText()

    def get_city_code(self):
        """Selected municipality code."""
        return self.city_input.currentData()

    def get_activity(self):
        """Selected LIPAS facility type code."""
        return self.activity_input.currentData()

    def get_weather_date(self):
        """Selected weather date as yyyy-MM-dd."""
        return self.date_input.date().toString("yyyy-MM-dd")

    def show_welcome(self, greeting, weather, suggestions):
        self.welcome_banner.show_welcome(greeting, weather, suggestions)

    def select_activity(self, code):
        """Select a facility type in the dropdown, by its LIPAS code."""
        index = self.activity_input.findData(code)
        if index >= 0:
            self.activity_input.setCurrentIndex(index)

    def show_results(self, location, weather, facilities):
        self.hide_loading()
        self._hide_results()

        if weather is not None:
            self.weather_view.show_weather(location, weather)

        if facilities:
            self._facilities = facilities
            self._center = (location.latitude, location.longitude)
            self.show_filtered(self.filter_panel.current_filter())

        self._show_missing_data(location, weather, facilities)

    def show_filtered(self, options):
        """Show the facilities that pass the filter, in the list and on
        the map. The full search result is kept, so a filter can be
        loosened again without searching."""
        if self._center is None:
            return  # no search has been made yet

        shown = apply_filter(self._facilities, options, self._center)
        self.filter_panel.show_facilities(shown, len(self._facilities))
        self.map.show_activities(*self._center, shown)
        self.map_group.show()

    def show_error(self, message):
        self.hide_loading()

        box = QMessageBox(self)
        box.setIcon(QMessageBox.Icon.Critical)
        box.setWindowTitle("Error")
        box.setText(str(message))
        box.exec()

    def hide_loading(self):
        self.find_button.setText(SEARCH_TEXT)
        self.find_button.setEnabled(True)

    # ---------- internals ----------

    def _on_find_clicked(self):
        self.find_button.setText(LOADING_TEXT)
        self.find_button.setEnabled(False)
        QApplication.processEvents()  # repaint the button before searching
        self.search_requested.emit()

    def _hide_results(self):
        """Hide previous results before displaying new ones."""
        for widget in (
            self.weather_view,
            self.filter_panel,
            self.map_group,
            self.no_data_label,
        ):
            widget.hide()

    def _show_missing_data(self, location, weather, facilities):
        messages = []
        if weather is None:
            messages.append(f"No weather data available for {location.name}.")
        if not facilities:
            messages.append("No facilities found for your selection.")

        if messages:
            self.no_data_label.setText("\n".join(messages))
            self.no_data_label.show()

    def _clear_message(self):
        self.no_data_label.clear()
        self.no_data_label.hide()