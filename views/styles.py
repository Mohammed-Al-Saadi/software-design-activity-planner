from string import Template

PALETTE = {
    "bg": "#F2F6EF",
    "surface": "#FFFFFF",
    "text": "#203B2D",
    "title": "#174A35",
    "heading": "#245C3B",
    "border": "#DCE7D8",
    "input_bg": "#F9FCF7",
    "input_border": "#C9D9C5",
    "input_hover": "#80A889",
    "input_focus": "#548563",
    "selection": "#DCEFE0",
    "primary": "#355B45",
    "primary_hover": "#477557",
    "primary_pressed": "#274433",
    "disabled": "#8FA897",
    "disabled_text": "#E8F0E9",
    "scroll_track": "#E7EEE4",
    "scroll_handle": "#B5C9B2",
    "error_bg": "#FDECEC",
    "error_text": "#A32626",
    "error_border": "#E8A4A4",
    "error_accent": "#C83C3C",
}

_QSS = Template("""
    QWidget {
        color: $text;
        font-size: 14px;
    }

    MainWindow, QScrollArea, QWidget#scrollContent {
        background-color: $bg;
    }

    QScrollArea {
        border: none;
    }

    /* Labels */
    QLabel {
        background-color: transparent;
        font-weight: bold;
        padding: 16px;
    }

    QLabel#appTitle {
        color: $title;
        font-size: 30px;
        padding: 8px 4px 14px 4px;
    }

    QLabel#fieldLabel {
        padding: 0 0 0 2px;
    }

    QLabel#noDataLabel {
        background-color: $error_bg;
        color: $error_text;
        font-size: 15px;
        padding: 14px 18px;
        border: 1px solid $error_border;
        border-left: 5px solid $error_accent;
        border-radius: 10px;
    }

    /* Cards */
    QGroupBox {
        background-color: $surface;
        color: $heading;
        border: 1px solid $border;
        border-radius: 16px;
        margin-top: 20px;
        padding: 16px;
        font-size: 21px;
        font-weight: bold;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top left;
        left: 18px;
        padding: 2px 10px;
        color: $heading;
        background-color: $bg;
    }

    /* Dropdowns and date input */
    QComboBox, QDateEdit {
        background-color: $input_bg;
        border: 1px solid $input_border;
        border-radius: 9px;
        padding: 10px 12px;
        min-height: 22px;
    }

    QComboBox:hover, QDateEdit:hover {
        border: 1px solid $input_hover;
    }

    QComboBox:focus, QDateEdit:focus {
        border: 2px solid $input_focus;
    }

    QComboBox QAbstractItemView {
        background-color: $surface;
        selection-background-color: $selection;
        selection-color: $text;
        border: 1px solid $input_border;
        padding: 5px;
    }

    /* Calendar popup */
    QCalendarWidget QWidget {
        background-color: $surface;
    }

    QCalendarWidget QToolButton {
        background-color: $primary;
        color: white;
        border-radius: 6px;
        padding: 7px;
        font-weight: bold;
        margin: 3px;
    }

    QCalendarWidget QToolButton:hover {
        background-color: $primary_hover;
    }

    QCalendarWidget QSpinBox {
        background-color: $bg;
        border: 1px solid $input_border;
        border-radius: 5px;
        padding: 4px;
    }

    QCalendarWidget QAbstractItemView {
        background-color: $surface;
        selection-background-color: $primary_hover;
        selection-color: white;
        border: none;
        outline: none;
    }

    /* Buttons */
    QPushButton {
        background-color: $primary;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 20px;
        font-weight: bold;
    }

    QPushButton:hover {
        background-color: $primary_hover;
    }

    QPushButton:pressed {
        background-color: $primary_pressed;
    }

    QPushButton:disabled {
        background-color: $disabled;
        color: $disabled_text;
    }

    /* Scrollbar */
    QScrollBar:vertical {
        background-color: $scroll_track;
        width: 10px;
        margin: 3px;
        border-radius: 5px;
    }

    QScrollBar::handle:vertical {
        background-color: $scroll_handle;
        border-radius: 5px;
        min-height: 30px;
    }

    QScrollBar::add-line:vertical,
    QScrollBar::sub-line:vertical {
        height: 0;
    }

    /* Error dialog */
    QMessageBox, QMessageBox QLabel {
        background-color: $surface;
    }

    QMessageBox QPushButton {
        border-radius: 8px;
        padding: 9px 20px;
        min-width: 80px;
    }
""")

STYLESHEET = _QSS.substitute(PALETTE)