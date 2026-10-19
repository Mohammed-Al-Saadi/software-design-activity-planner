
from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QGroupBox, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
)


class WelcomeBanner(QGroupBox):
    """A box at the top: greeting, weather in Finland, clickable ideas."""

    # Announces the type code of the suggestion the user clicked
    activity_chosen = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)

        # Overall banner appearance
        self.setObjectName("welcomeBanner")
        self.setStyleSheet("""
            QGroupBox#welcomeBanner {
                background-color: #EAF5FF;
                border: 1px solid #C7E2F8;
                border-radius: 18px;
                padding: 16px;
                margin-top: 8px;
            }

            QLabel {
                color: #203B56;
                background: transparent;
            }

            QPushButton {
                background-color: #FFFFFF;
                color: #245780;
                border: 1px solid #C5DDF1;
                border-radius: 12px;
                padding: 9px 15px;
                font-size: 13px;
                font-weight: 600;
            }

            QPushButton:hover {
                background-color: #D5EAFE;
                border: 1px solid #80B9E8;
            }

            QPushButton:pressed {
                background-color: #B9DAF8;
            }
        """)

        # Greeting
        self.greeting_label = QLabel()
        self.greeting_label.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: #174A75;
            padding-bottom: 5px;
        """)

        # Weather information
        self.weather_label = QLabel()
        self.weather_label.setStyleSheet("""
            font-size: 22px;
            color: #355B78;
            padding-bottom: 8px;
        """)

        # Horizontal row for activity buttons
        self.suggestions_row = QHBoxLayout()
        self.suggestions_row.setSpacing(10)

        # Main vertical layout
        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.addWidget(self.greeting_label)
        layout.addWidget(self.weather_label)
        layout.addLayout(self.suggestions_row)

        self.hide()

    def show_welcome(self, greeting, weather, suggestions):
        # Display greeting
        self.greeting_label.setText(f"☀️  {greeting}!")

        # Choose a decorative icon based on the weather description
        description = (weather.description or "").lower()

        if "thunder" in description:
            icon = "⛈️"
        elif "rain" in description or "drizzle" in description:
            icon = "🌧️"
        elif "snow" in description or "sleet" in description:
            icon = "❄️"
        elif "fog" in description:
            icon = "🌫️"
        elif "cloud" in description or "overcast" in description:
            icon = "☁️"
        elif "clear" in description or "sun" in description:
            icon = "☀️"
        else:
            icon = "🌤️"

        # Build weather text
        text = f"{icon}  Finland right now: {weather.temperature:.0f} °C"

        if weather.description:
            text += f", {description}"

        self.weather_label.setText(
            text + "  •  Average of 7 cities in FINLAND"
        )

        # Remove previous suggestion buttons
        self._clear_suggestions()

        # Add a label and buttons for suggested activities
        title = QLabel("🌿  Try these activities")
        title.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: #245780;
        """)
        self.suggestions_row.addWidget(title)

        for name, code in suggestions:
            button = QPushButton(name)
            button.setCursor(__import__("PySide6.QtCore", fromlist=["Qt"]).Qt.CursorShape.PointingHandCursor)

            # Preserve each button's own activity code
            button.clicked.connect(
                lambda checked=False, code=code:
                    self.activity_chosen.emit(code)
            )

            self.suggestions_row.addWidget(button)

        self.suggestions_row.addStretch()

        # Display the banner
        self.show()

    def _clear_suggestions(self):
        while self.suggestions_row.count():
            item = self.suggestions_row.takeAt(0)

            if item.widget() is not None:
                item.widget().deleteLater()
