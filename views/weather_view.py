
from PySide6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QGridLayout, QGroupBox
)
from views.weather_chart import WeatherChart


class WeatherView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.max_temp = QLabel("-- °C")
        self.min_temp = QLabel("-- °C")
        self.wind = QLabel("-- km/h")
        self.rain = QLabel("-- mm")
        self.weather_result = QLabel()
        self.weather_result.setWordWrap(True)

        self.weather_chart = WeatherChart(self)

        layout = QVBoxLayout(self)
        group = QGroupBox("Weather Forecast")
        group_layout = QVBoxLayout(group)
        cards = QGridLayout()

        for title, label, row, col in [
            ("Max temperature", self.max_temp, 0, 0),
            ("Min temperature", self.min_temp, 0, 1),
            ("Max wind", self.wind, 1, 0),
            ("Precipitation", self.rain, 1, 1),
        ]:
            card = QGroupBox(title)
            card_layout = QVBoxLayout(card)
            label.setStyleSheet(
                "font-size: 18px; font-weight: bold; color: #B55A1F;"
            )
            card_layout.addWidget(label)
            cards.addWidget(card, row, col)

        group_layout.addWidget(self.weather_result)
        group_layout.addLayout(cards)
        group_layout.addWidget(self.weather_chart)
        layout.addWidget(group)

    def update_weather(self, max_temp, min_temp, wind, rain):
        self.max_temp.setText(
            f"{max_temp} °C" if max_temp is not None else "-- °C"
        )
        self.min_temp.setText(
            f"{min_temp} °C" if min_temp is not None else "-- °C"
        )
        self.wind.setText(
            f"{wind} km/h" if wind is not None else "-- km/h"
        )
        self.rain.setText(
            f"{rain} mm" if rain is not None else "-- mm"
        )

    def show_temperature_chart(self, hourly, selected_date):
        self.weather_chart.plot_temperature(hourly, selected_date)
    def show_weather(self, location, weather):
        self.update_weather(
            weather.temperature_max,
            weather.temperature_min,
            weather.wind_speed,
            weather.precipitation,
        )
        self.weather_result.setText(f"{location.name} · {weather.date}")
        self.show_temperature_chart(weather.hourly, weather.date)
        self.show()