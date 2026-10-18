
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QPen, QColor, QFont
from PySide6.QtWidgets import QVBoxLayout, QWidget
from PySide6.QtCharts import (
    QChart,
    QChartView,
    QLineSeries,
    QValueAxis,
    QScatterSeries,
)


class WeatherChart(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setMinimumHeight(340)

        # Temperature line
        self.series = QLineSeries()
        self.series.setName("Temperature")

        pen = QPen(QColor("#B55A1F"))
        pen.setWidth(3)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        self.series.setPen(pen)

        # Temperature points
        self.points = QScatterSeries()
        self.points.setName("Temperature points")
        self.points.setMarkerSize(8)
        self.points.setColor(QColor("#B55A1F"))
        self.points.setBorderColor(QColor("#FFFFFF"))

        # Chart
        self.chart = QChart()
        self.chart.addSeries(self.series)
        self.chart.addSeries(self.points)

        self.chart.setTitle("Hourly Temperature")
        self.chart.setAnimationOptions(
            QChart.AnimationOption.SeriesAnimations
        )
        self.chart.setBackgroundBrush(QColor("#FFFFFF"))
        self.chart.setPlotAreaBackgroundVisible(True)
        self.chart.setPlotAreaBackgroundBrush(
            QColor("#FAF7F4")
        )
        self.chart.setMargins(
            self.chart.margins().__class__(12, 12, 12, 12)
        )
        self.chart.legend().hide()

        # Chart title font
        title_font = QFont()
        title_font.setPointSize(14)
        title_font.setBold(True)
        self.chart.setTitleFont(title_font)
        self.chart.setTitleBrush(QColor("#292524"))

        # X-axis: hours
        self.axis_x = QValueAxis()
        self.axis_x.setTitleText("Time")
        self.axis_x.setRange(0, 23)
        self.axis_x.setTickCount(7)
        self.axis_x.setLabelFormat("%02d:00")
        self.axis_x.setLabelsColor(QColor("#57534E"))
        self.axis_x.setTitleBrush(QColor("#57534E"))
        self.axis_x.setGridLineColor(QColor("#E7E5E4"))
        self.axis_x.setLineVisible(False)
        self.axis_x.setMinorGridLineVisible(False)

        # Y-axis: temperature
        self.axis_y = QValueAxis()
        self.axis_y.setTitleText("Temperature (°C)")
        self.axis_y.setRange(0, 20)
        self.axis_y.setLabelFormat("%.1f")
        self.axis_y.setLabelsColor(QColor("#57534E"))
        self.axis_y.setTitleBrush(QColor("#57534E"))
        self.axis_y.setGridLineColor(QColor("#E7E5E4"))
        self.axis_y.setLineVisible(False)
        self.axis_y.setMinorGridLineVisible(False)

        self.chart.addAxis(
            self.axis_x,
            Qt.AlignmentFlag.AlignBottom
        )
        self.chart.addAxis(
            self.axis_y,
            Qt.AlignmentFlag.AlignLeft
        )

        self.series.attachAxis(self.axis_x)
        self.series.attachAxis(self.axis_y)
        self.points.attachAxis(self.axis_x)
        self.points.attachAxis(self.axis_y)

        # Chart view
        chart_view = QChartView(self.chart)
        chart_view.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )
        chart_view.setMinimumHeight(320)
        chart_view.setStyleSheet(
            "border: none; background: white;"
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(chart_view)

    def plot_temperature(self, hourly, selected_date):
        self.series.clear()
        self.points.clear()

        times = hourly.get("time", [])
        temperatures = hourly.get("temperature_2m", [])
        values = []

        for time, temperature in zip(times, temperatures):
            if (
                time.startswith(selected_date)
                and temperature is not None
            ):
                hour = int(time[11:13])

                self.series.append(hour, temperature)
                self.points.append(hour, temperature)
                values.append(temperature)

        if not values:
            self.chart.setTitle(
                f"No hourly data available for {selected_date}"
            )
            self.axis_y.setRange(0, 20)
            return

        minimum = min(values)
        maximum = max(values)

        # Add space above and below the temperatures
        if minimum == maximum:
            minimum -= 1
            maximum += 1

        padding = max((maximum - minimum) * 0.15, 1)

        self.axis_y.setRange(
            minimum - padding,
            maximum + padding
        )

        self.chart.setTitle(
            f"Hourly Temperature · {selected_date}"
        )
