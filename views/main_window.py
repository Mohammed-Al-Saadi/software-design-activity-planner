from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QGroupBox,
    QLabel,
    QMessageBox,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from services.facility_filter import apply_filter
from views.filter_panel import FilterPanel
from views.map_widget import MapWidget
from views.search_panel import SearchPanel
from views.css.mainStyles import STYLESHEET
from views.weather_view import WeatherView
from views.welcome_banner import WelcomeBanner

MAP_MIN_HEIGHT = 450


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

        self.search_panel = SearchPanel()
        self.search_panel.search_requested.connect(self.search_requested.emit)
        self.search_panel.activity_changed.connect(self._clear_message)
        self._create_result_widgets()
        self._build_layout()

    # ---------- construction ----------

    def _create_result_widgets(self):
        self.welcome_banner = WelcomeBanner()
        self.welcome_banner.activity_chosen.connect(self.select_activity)

        self.no_data_label = QLabel()
        self.no_data_label.setObjectName("noDataLabel")
        self.no_data_label.setWordWrap(True)
        self.no_data_label.hide()

        self.weather_view = WeatherView()
        self.weather_view.hide()

#        self.filter_panel = FilterPanel()
#        self.filter_panel.filter_changed.connect(self.show_filtered)

        self.filter_panel = FilterPanel()

        self.filter_panel.filter_changed.connect(
            self.show_filtered
        )

        self.filter_panel.facility_selected.connect(
            self.map_show_selected_facility
        )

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
            self.search_panel,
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

    # ---------- public API (used by the controller) ----------

    def get_city(self):
        """Selected municipality name."""
        return self.search_panel.get_city()

    def get_city_code(self):
        """Selected municipality code."""
        return self.search_panel.get_city_code()

    def get_activity(self):
        """Selected LIPAS facility type code."""
        return self.search_panel.get_activity()

    def get_weather_date(self):
        """Selected weather date as yyyy-MM-dd."""
        return self.search_panel.get_weather_date()

    def show_welcome(self, greeting, weather, suggestions):
        self.welcome_banner.show_welcome(greeting, weather, suggestions)

    def select_activity(self, code):
        """Select a facility type in the dropdown, by its LIPAS code."""
        self.search_panel.select_activity(code)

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

#    def map_show_selected_facility(self, facility):
#        
#        print("Selected facility:", facility)
#        
#        if not isinstance(facility, dict):
#            return
#
#        latitude = facility.get("latitude")
#        longitude = facility.get("longitude")
#
#        if latitude is None or longitude is None:
#            print("Facility coordinates missing!")
#            return
#
#        self.map_widget.page().runJavaScript(
#            f"window.openFacility({latitude}, {longitude});"
#        )

    def map_show_selected_facility(self, facility):

        print("Selected facility:", facility)
        print("Latitude:", facility.latitude)
        print("Longitude:", facility.longitude)

        if not facility.has_position:
            print("Facility has no coordinates!")
            return

        latitude = facility.latitude
        longitude = facility.longitude

        self.map.page().runJavaScript(
            f"window.openFacility({latitude}, {longitude});"
    )


    def show_error(self, message):
        self.hide_loading()

        box = QMessageBox(self)
        box.setIcon(QMessageBox.Icon.Critical)
        box.setWindowTitle("Error")
        box.setText(str(message))
        box.exec()

    def hide_loading(self):
        self.search_panel.set_loading(False)

    # ---------- internals ----------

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