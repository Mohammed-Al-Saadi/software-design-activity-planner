from PySide6.QtCore import QDate, Signal
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDateEdit,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

from data.facility_types import FACILITY_TYPES
from data.municipalities import MUNICIPALITIES

MAX_FORECAST_DAYS = 15
SEARCH_TEXT = "Find activities"
LOADING_TEXT = "Loading..."


class SearchPanel(QGroupBox):
    search_requested = Signal()
    activity_changed = Signal()

    def __init__(self, parent=None):
        super().__init__("Plan your activity", parent)

        self.city_input = self._make_combo(
            "Select your desired location", MUNICIPALITIES
        )
        self.activity_input = self._make_combo(
            "Select an activity type", FACILITY_TYPES
        )
#        self.activity_input.currentIndexChanged.connect(
#            self.activity_changed.emit
#        )
        self.activity_input.currentIndexChanged.connect(
            lambda index: self.activity_changed.emit()
        )

        today = QDate.currentDate()
        self.date_input = QDateEdit(today)
        self.date_input.setCalendarPopup(True)
        self.date_input.setDisplayFormat("dd.MM.yyyy")
        self.date_input.setDateRange(today, today.addDays(MAX_FORECAST_DAYS))

        self.find_button = QPushButton(SEARCH_TEXT)
        self.find_button.clicked.connect(self._on_find_clicked)

        self._build_layout()

    def get_city(self):
        return self.city_input.currentText()

    def get_city_code(self):
        return self.city_input.currentData()

    def get_activity(self):
        return self.activity_input.currentData()

    def get_weather_date(self):
        return self.date_input.date().toString("yyyy-MM-dd")

    def select_activity(self, code):
        index = self.activity_input.findData(code)
        if index >= 0:
            self.activity_input.setCurrentIndex(index)

    def set_loading(self, loading):
        self.find_button.setText(LOADING_TEXT if loading else SEARCH_TEXT)
        self.find_button.setEnabled(not loading)

    def _build_layout(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(18)

        row = QHBoxLayout()
        row.setSpacing(20)
        row.addLayout(self._labeled("City:", self.city_input), 1)
        row.addLayout(self._labeled("Activity:", self.activity_input), 1)

        layout.addLayout(row)
        layout.addLayout(self._labeled("Date:", self.date_input))
        layout.addWidget(self.find_button)

    def _on_find_clicked(self):
        self.set_loading(True)
        QApplication.processEvents()
        self.search_requested.emit()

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
