from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QGroupBox,
    QLabel,
    QLineEdit,
    QListWidget,
    QVBoxLayout,
    QHBoxLayout,
    QSizePolicy,
    QListWidgetItem,
)
from views.css.filterpanelStyles import STYLESHEET
from services.facility_filter import SORT_OPTIONS, FacilityFilter
class FilterPanel(QGroupBox):
   #Design pattern used :observer , uses signal to announce to FacilityFilter 
   # after user action so the panel doesnot know whos listening 
    filter_changed = Signal(object)
    facility_selected = Signal(object)

    def __init__(self, parent=None):
        super().__init__("Filter and sort results", parent)
        
        self.setStyleSheet(STYLESHEET)

        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Filter by Facility name. ")
        self.text_input.setClearButtonEnabled(True)

        self.contact_input = QCheckBox("Only with website, phone or email")

        self.sort_input = QComboBox()
        for text, value in SORT_OPTIONS:
            self.sort_input.addItem(text, value)

        self.count_label = QLabel()

        self.list_widget = QListWidget()
        self.list_widget.setMinimumHeight(180)
        self.list_widget.itemClicked.connect(self._on_facility_selected)

        # Main filter layout
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout.setSpacing(12)

        # Search input and checkbox on the same row
        filter_row = QHBoxLayout()
        filter_row.setAlignment(Qt.AlignmentFlag.AlignLeft)
        filter_row.setSpacing(15)

        self.text_input.setMinimumWidth(400)
        self.text_input.setMaximumWidth(550)
        self.text_input.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        filter_row.addWidget(self.text_input, 2)
        filter_row.addWidget(self.contact_input, 1)
        filter_row.addStretch()

        layout.addWidget(QLabel("Filter:"))
        layout.addLayout(filter_row)

        # Sorting underneath
        layout.addWidget(QLabel("Sort by:"))

        self.sort_input.setMinimumWidth(250)
        self.sort_input.setMaximumWidth(400)

        layout.addWidget(self.sort_input)

        # Results
        layout.addWidget(self.count_label)
        layout.addWidget(self.list_widget)

        # Wait a moment after the last key press before announcing, so
        # the map is not redrawn for every single letter.
        self._typing_timer = QTimer(self)
        self._typing_timer.setSingleShot(True)
        self._typing_timer.setInterval(500)
        self._typing_timer.timeout.connect(self._announce)

        self.text_input.textChanged.connect(self._restart_timer)
        self.contact_input.toggled.connect(self._announce)
        self.sort_input.currentIndexChanged.connect(self._announce)

        self.hide()

    def current_filter(self):
        """What the user has chosen right now, as a FacilityFilter."""
        return FacilityFilter(
            text=self.text_input.text(),
            only_contactable=self.contact_input.isChecked(),
            sort_by=self.sort_input.currentData(),
        )

    def show_facilities(self, shown, total):
    #Show the facilities that passed the filter.
    # 'total' is how many there were before filtering.
        self.count_label.setText(f"Showing {len(shown)} of {total} facilities")

        self.list_widget.clear()
        for facility in shown:
            line = facility.name
            if facility.address:
                line += f" - {facility.address}"
                
#           self.list_widget.addItem(line)
    
            item = QListWidgetItem(line)
            item.setData(Qt.ItemDataRole.UserRole, facility)
            self.list_widget.addItem(item)

        self.show()

    def _restart_timer(self, *_):
        self._typing_timer.start()

    def _announce(self, *_):
        # *_ accepts and ignores the value Qt passes along with a signal
        self.filter_changed.emit(self.current_filter())

    def _on_facility_selected(self, item):
        facility = item.data(Qt.ItemDataRole.UserRole)
        if facility is not None:
            self.facility_selected.emit(facility)