
import json
import html

from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView


class MapWidget(QWebEngineView):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.activities = []
        self.latitude = 61.4978
        self.longitude = 23.7610
        self.map_ready = False

        self.loadFinished.connect(self._on_map_loaded)
        self.setHtml(self._map_html(), QUrl("https://localhost/"))

    def _map_html(self):
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">

            <link rel="stylesheet"
                  href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">

            <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js">
            </script>

            <style>
                html, body, #map {
                    height: 100%;
                    margin: 0;
                }
            </style>
        </head>

        <body>
            <div id="map"></div>

            <script>
                const map = L.map("map").setView([61.4978, 23.7610], 12);

                L.tileLayer(
                    "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
                    { attribution: "&copy; OpenStreetMap contributors" }
                ).addTo(map);

                let markers = [];
                 let center = [61.4978, 23.7610];
                let fitPending = false;

                const mapBox = document.getElementById("map");

                    function fitToMarkers() {
                        if (mapBox.clientWidth === 0 || mapBox.clientHeight === 0) {
                            return;
                        }
                        map.invalidateSize({ animate: false, pan: false });

                        if (markers.length) {
                            map.fitBounds(
                                L.featureGroup(markers).getBounds().pad(0.15),
                                { maxZoom: 14, animate: false }
                            );
                        } else {
                            map.setView(center, 12, { animate: false });
                        }
                    }

window.updateFacilities = function(facilities, lat, lon) {
    markers.forEach(marker => map.removeLayer(marker));
    markers = [];
    center = [lat, lon];

    facilities.forEach(f => {
        const marker = L.marker([f.latitude, f.longitude]).addTo(map);
        marker.bindPopup(f.popup);
        markers.push(marker);
    });

    fitPending = true;
    fitToMarkers();
};

new ResizeObserver(() => {
    if (mapBox.clientWidth === 0 || mapBox.clientHeight === 0) {
        return;
    }
    if (fitPending) {
        fitToMarkers();
    } else {
        map.invalidateSize({ animate: false });
    }
}).observe(mapBox);

["pointerdown", "wheel", "keydown"].forEach(eventName => {
    mapBox.addEventListener(eventName, () => { fitPending = false; }, { passive: true });
});
            </script>
        </body>
        </html>
        """

    def _on_map_loaded(self, success):
        self.map_ready = success
        if success:
            self._update_map()

    def show_activities(self, latitude, longitude, activities):
        self.latitude = latitude
        self.longitude = longitude
        self.activities = activities or []
        self._update_map()

    def _get_coordinates(self, facility):
        data = facility.raw_data if hasattr(facility, "raw_data") else facility

        features = data.get("location", {}).get(
            "geometries", {}
        ).get("features", [])

        points = []

        def collect(value):
            if not isinstance(value, list):
                return

            if (
                len(value) >= 2
                and isinstance(value[0], (int, float))
                and isinstance(value[1], (int, float))
            ):
                lon, lat = value[:2]
                if -180 <= lon <= 180 and -90 <= lat <= 90:
                    points.append((lon, lat))
                return

            for item in value:
                collect(item)

        for feature in features:
            collect(feature.get("geometry", {}).get("coordinates", []))

        if not points:
            return None

        lon = sum(p[0] for p in points) / len(points)
        lat = sum(p[1] for p in points) / len(points)

        return lat, lon

    def _format_value(self, value):
        """Convert nested API data into readable HTML."""
        if isinstance(value, dict):
            return "".join(
                f"<details><summary>{html.escape(str(key))}</summary>"
                f"{self._format_value(item)}</details>"
                for key, item in value.items()
                if key not in ("geometries", "coordinates")
                and item is not None
                and item != ""
            )

        if isinstance(value, list):
            return "<ul>" + "".join(
                f"<li>{self._format_value(item)}</li>"
                for item in value
            ) + "</ul>"

        if value is None or value == "":
            return ""

        text = str(value)

        if text.startswith(("https://", "http://")):
            url = html.escape(text, quote=True)
            return f'<a href="{url}" target="_blank">{url}</a>'

        return html.escape(text)

    def _create_popup(self, facility):
        location = facility.get("location") or {}
        facility_type = facility.get("type") or {}

        details = {
            "Type": facility_type.get("type-code"),
            "Address": location.get("address"),
            "Postal code": location.get("postal-code"),
            "City": location.get("postal-office"),
            "Status": facility.get("status"),
            "Description": facility.get("comment"),
            "Activities": facility.get("activities"),
            "Owner": facility.get("owner"),
            "Phone": facility.get("phone-number"),
            "Email": facility.get("email"),
            "Website": facility.get("www"),
        }

        name = html.escape(
            str(facility.get("name") or "Unnamed facility")
        )

        content = ""

        for label, value in details.items():
            if value is None or value == "":
                continue

            content += (
                f"<p><b>{html.escape(label)}:</b> "
                f"{self._format_value(value)}</p>"
            )

        return (
            "<div>"
            f"<h3>{name}</h3>"
            f"{content}"
            "</div>"
        )

    def _update_map(self):
        if not self.map_ready:
            return

        facilities = []

        for item in self.activities:
            data = item.raw_data if hasattr(item, "raw_data") else item

            if not isinstance(data, dict):
                continue

            coordinates = self._get_coordinates(data)
            if coordinates is None:
                continue

            latitude, longitude = coordinates

            facilities.append({
                "latitude": latitude,
                "longitude": longitude,
                "popup": self._create_popup(data)
            })

        print("Facilities received:", len(self.activities))
        print("Markers created:", len(facilities))

        data_json = json.dumps(
            facilities,
            ensure_ascii=False
        ).replace("</", "<\\/")

        self.page().runJavaScript(
            "window.updateFacilities("
            f"{data_json}, {self.latitude}, {self.longitude});"
        )
