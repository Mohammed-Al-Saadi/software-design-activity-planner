
from PySide6.QtCore import Signal, Qt
from PySide6.QtWidgets import (
    QGroupBox, QHBoxLayout, QLabel, QPushButton, QVBoxLayout
)


class WelcomeBanner(QGroupBox):
    activity_chosen = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("welcomeBanner")
        self.setStyleSheet("""
            QGroupBox#welcomeBanner {
                background: #EAF5FF;
                border: 1px solid #C7E2F8;
                border-radius: 18px;
                padding: 16px;
                margin-top: 8px;
            }
            QLabel { color: #203B56; background: transparent; }
            QPushButton {
                background: white;
                color: #245780;
                border: 1px solid #C5DDF1;
                border-radius: 12px;
                padding: 9px 15px;
            }
            QPushButton:hover { background: #D5EAFE; }
        """)

        self.greeting_label = QLabel()
        self.greeting_label.setStyleSheet("font-size: 32px; font-weight: bold;")

        self.weather_label = QLabel()
        self.weather_label.setStyleSheet("font-size: 22px;")

        self.suggestions_row = QHBoxLayout()

        layout = QVBoxLayout(self)
        layout.addWidget(self.greeting_label)
        layout.addWidget(self.weather_label)
        layout.addLayout(self.suggestions_row)

        self.hide()

    def show_welcome(self, greeting, weather, suggestions):
        self.greeting_label.setText(f"☀️ {greeting}!")

        description = (weather.description or "").lower()
        icons = {
            "thunder": "⛈️", "rain": "🌧️", "drizzle": "🌧️",
            "snow": "❄️", "sleet": "❄️", "fog": "🌫️",
            "cloud": "☁️", "overcast": "☁️",
            "clear": "☀️", "sun": "☀️"
        }
        icon = next(
            (value for key, value in icons.items() if key in description),
            "🌤️"
        )

        text = f"{icon} Finland right now: {weather.temperature:.0f} °C"
        if description:
            text += f", {description}"
        self.weather_label.setText(text + " • Average of 7 cities in Finland")

        self._clear_suggestions()

        title = QLabel("🌿 Try these activities")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        self.suggestions_row.addWidget(title)

        for name, code in suggestions:
            button = QPushButton(name)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.clicked.connect(
                lambda checked=False, c=code: self.activity_chosen.emit(c)
            )
            self.suggestions_row.addWidget(button)

        self.suggestions_row.addStretch()
        self.show()

    def _clear_suggestions(self):
        while self.suggestions_row.count():
            item = self.suggestions_row.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
