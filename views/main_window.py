
from PySide6.QtCore import QDate, Signal
from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QComboBox,
    QGroupBox,
    QScrollArea,
    QDateEdit,
    QMessageBox,
    QLabel,
)
from PySide6.QtWidgets import QApplication

from data.municipalities import MUNICIPALITIES
from data.facility_types import FACILITY_TYPES
from views.weather_view import WeatherView
from views.map_widget import MapWidget
from views.welcome_banner import WelcomeBanner
from views.filter_panel import FilterPanel
from services.facility_filter import apply_filter


class MainWindow(QWidget):

    # Observer pattern: the window announces this when the user
    # asks for a search. It does not know who is listening.
    search_requested = Signal()

    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
            QWidget {
                color: #203B2D;
                font-size: 14px;
            }

            MainWindow {
                background-color: #F2F6EF;
            }

            QScrollArea {
                background-color: #F2F6EF;
                border: none;
            }

            QWidget#scrollContent {
                background-color: #F2F6EF;
            }

            QLabel#appTitle {
                color: #174A35;
                font-size: 30px;
                font-weight: bold;
                padding: 8px 4px 14px 4px;
                background: transparent;
            }
            
            QGroupBox {
                background-color: #FFFFFF;
                color: #245C3B;
                border: 1px solid #DCE7D8;
                border-radius: 16px;
                margin-top: 20px;
                padding: 16px;
                font-size: 21px;
                font-weight: bold;
            }
            QPushButton:disabled {
                background-color: #8FA897;
                color: #E8F0E9;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 18px;
                padding: 2px 10px;
                color: #245C3B;
                background-color: #F2F6EF;
            }

            QGroupBox#searchGroup,
            QGroupBox#mapGroup {
                background-color: #FFFFFF;
                color: #245C3B;
                border: 1px solid #DCE7D8;
                border-radius: 16px;
            }
            
            

            /* Normal labels */
            QLabel {
                background-color: transparent;
                color: #203B2D;
                font-size: 14px;
                font-weight: bold;
                padding : 16px;
                
            }

            /* Dropdowns and date input */
            QComboBox, QDateEdit {
                background-color: #F9FCF7;
                color: #203B2D;
                border: 1px solid #C9D9C5;
                border-radius: 9px;
                padding: 10px 12px;
                min-height: 22px;
            }

            QComboBox:hover, QDateEdit:hover {
                border: 1px solid #80A889;
            }

            QComboBox:focus, QDateEdit:focus {
                border: 2px solid #548563;
            }

            QComboBox QAbstractItemView {
                background-color: #FFFFFF;
                color: #203B2D;
                selection-background-color: #DCEFE0;
                selection-color: #203B2D;
                border: 1px solid #C9D9C5;
                padding: 5px;
            }
            
            QCalendarWidget QWidget {
            background-color: #FFFFFF;
             color: #203B2D;
            }

            QCalendarWidget QToolButton {
                background-color: #355B45;
                color: white;
                border-radius: 6px;
                padding: 7px;
                font-weight: bold;
                margin: 3px;
            }

            QCalendarWidget QToolButton:hover {
                background-color: #477557;
            }

            QCalendarWidget QSpinBox {
                background-color: #F2F6EF;
                color: #203B2D;
                border: 1px solid #C9D9C5;
                border-radius: 5px;
                padding: 4px;
            }

            QCalendarWidget QAbstractItemView {
                background-color: white;
                color: #203B2D;
                selection-background-color: #477557;
                selection-color: white;
                border: none;
                outline: none;
            }

            /* Buttons */
            QPushButton {
                background-color: #355B45;
                color: #FFFFFF;
                border: none;
                border-radius: 10px;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #477557;
                color: #FFFFFF;
            }

            QPushButton:pressed {
                background-color: #274433;
                color: #FFFFFF;
            }

            /* Scrollbar */
            QScrollBar:vertical {
                background-color: #E7EEE4;
                width: 10px;
                margin: 3px;
                border-radius: 5px;
            }

            QScrollBar::handle:vertical {
                background-color: #B5C9B2;
                border-radius: 5px;
                min-height: 30px;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }

            /* Missing data message */
            QLabel#noDataLabel {
                background-color: #FDECEC;
                color: #A32626;
                font-size: 15px;
                font-weight: bold;
                padding: 14px 18px;
                border: 1px solid #E8A4A4;
                border-left: 5px solid #C83C3C;
                border-radius: 10px;
            }

            /* Error message dialog */
            QMessageBox {
                background-color: #FFFFFF;
                color: #203B2D;
            }

            QMessageBox QLabel {
                background-color: #FFFFFF;
                color: #203B2D;
                font-size: 14px;
            }

            QMessageBox QPushButton {
                background-color: #355B45;
                color: #FFFFFF;
                border: none;
                border-radius: 8px;
                padding: 9px 20px;
                min-width: 80px;
            }

            QMessageBox QPushButton:hover {
                background-color: #477557;
                color: #FFFFFF;
            }
        """)

        self.setWindowTitle("Finnish Outdoor Activity Planner")
        self.resize(1280, 960)
        
        # The facilities of the initial search, before filtering, and the
        # coordinates of the searched city (used to sort by distance)
        self._facilities = []
        self._center = None
        
        
        self.create_inputs()
        self.create_layout()

    def on_find_clicked(self):
        self.find_button.setText("Loading...")
        self.find_button.setEnabled(False)
        QApplication.processEvents()   # repaint the button before the search starts
        self.search_requested.emit()

    def hide_loading(self):
        self.find_button.setText("Find activities")
        self.find_button.setEnabled(True)
    def create_inputs(self):

        # City / municipality dropdown
        self.city_input = QComboBox()
        self.city_input.addItem(
            "Select your desired location", None
        )

        for name, code in MUNICIPALITIES:
            self.city_input.addItem(name, code)

        # Facility type dropdown
        self.activity_input = QComboBox()
        self.activity_input.addItem(
            "Select an activity type", None
        )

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
        self.find_button.clicked.connect(self.on_find_clicked)

    def create_layout(self):

        layout = QVBoxLayout(self)

        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        content = QWidget()
        content.setObjectName("scrollContent")
        content.setAutoFillBackground(True)

        content_layout = QVBoxLayout(content)

        # Welcome box
        self.welcome_banner = WelcomeBanner()
        self.welcome_banner.activity_chosen.connect(
            self.select_activity
        )

        # Search form
        search_group = QGroupBox("Plan your activity")
        search_group.setObjectName("searchGroup")

        form = QVBoxLayout(search_group)
        form.setSpacing(18)

        # City and Activity side by side
        input_layout = QHBoxLayout()
        input_layout.setSpacing(20)

        city_layout = QVBoxLayout()
        city_layout.setSpacing(8)
        city_layout.addWidget(QLabel("City:"))
        city_layout.addWidget(self.city_input)

        activity_layout = QVBoxLayout()
        activity_layout.setSpacing(8)
        activity_layout.addWidget(QLabel("Activity:"))
        activity_layout.addWidget(self.activity_input)

        input_layout.addLayout(city_layout)
        input_layout.addLayout(activity_layout)
        
        input_layout.setStretch(0, 1)
        input_layout.setStretch(1, 1)

        form.addLayout(input_layout)

        # Date underneath, with its label above
        date_layout = QVBoxLayout()
        date_layout.setSpacing(8)
        date_layout.addWidget(QLabel("Date:"))
        
        date_layout.addWidget(self.date_input)
        
        #date_layout.setStretch(0, 1)
        
        form.addLayout(date_layout)

        # Search button
        form.addWidget(self.find_button)

        # Message for missing data
        self.no_data_label = QLabel()
        self.no_data_label.setObjectName("noDataLabel")
        self.no_data_label.setWordWrap(True)
        self.no_data_label.hide()
        
      
        # clear the error message after the user chooses another activity 
        
        self.activity_input.currentIndexChanged.connect(
        self.clear_error_message
        )

        # Weather section
        self.weather_view = WeatherView()
        self.weather_view.hide()
        
        #Panel for filtering
        self.filter_panel = FilterPanel()
        self.filter_panel.filter_changed.connect(self.show_filtered)

        # Create map
        self.map = MapWidget()

        self.map_group = QGroupBox("Nearby Activities")
        self.map_group.setObjectName("mapGroup")

        map_layout = QVBoxLayout(self.map_group)
        map_layout.addWidget(self.map)

        self.map.setMinimumHeight(450)
        self.map_group.hide()

        # Add widgets
        content_layout.addWidget(self.welcome_banner)
        content_layout.addWidget(search_group)
        content_layout.addWidget(self.no_data_label)
        content_layout.addWidget(self.weather_view)
        content_layout.addWidget(self.filter_panel)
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

    # Show welcome banner
    def show_welcome(self, greeting, weather, suggestions):
        self.welcome_banner.show_welcome(
            greeting, weather, suggestions
        )

    def select_activity(self, code):
        """Select a facility type in the dropdown, by its LIPAS code."""
        index = self.activity_input.findData(code)

        if index >= 0:
            self.activity_input.setCurrentIndex(index)

    def show_results(self, location, weather, facilities):
        self.hide_loading()

        # Hide previous results before displaying new ones
        self.weather_view.hide()
        self.filter_panel.hide()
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
            self._facilities = facilities
            self._center = (location.latitude, location.longitude)
            self.show_filtered(self.filter_panel.current_filter())

            self.map_group.show()

        # Display messages for missing data
        messages = []

        if weather is None:
            messages.append(
                f"No weather data available for {location.name}."
            )

        if not facilities:
            messages.append(
                "No facilities found for your selection."
            )

        if messages:
            self.no_data_label.setText("\n".join(messages))
            self.no_data_label.show()
            
            
    def show_filtered(self, options):
        #Show all the facilities that pass the filter, in the list and on
        #the map. The full result of the search is kept, so a filter can
        #be loosened again without searching.
        if self._center is None:
            return      # no search has been made yet

        shown = apply_filter(self._facilities, options, self._center)

        self.filter_panel.show_facilities(shown, len(self._facilities))

        latitude, longitude = self._center
        self.map.show_activities(latitude, longitude, shown)
        self.map_group.show()

    def show_error(self, message):
        self.hide_loading()

        msg = QMessageBox(self)

        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle("Error")
        msg.setText(str(message))
        msg.setStandardButtons(
            QMessageBox.StandardButton.Ok
        )

        msg.exec()
    # clear the error message 
    def clear_error_message(self):
        self.no_data_label.clear()
        self.no_data_label.hide()