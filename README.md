# Finnish Outdoor Activity Planner

A desktop application for planning outdoor activities in Finland. The application combines selected municipality, activity type, date, weather forecast and nearby sports facilities into one view.

This project was developed as part of the **Software Design course at Tampere University**.

## Features

- Select a Finnish municipality and a LIPAS facility type
- Choose a forecast date between today and 15 days ahead
- View daily maximum and minimum temperature, wind speed and precipitation
- Display an hourly temperature chart for the selected date
- Show up to 15 matching facilities from the LIPAS service
- Filter facilities by name
- Show only facilities with a website, phone number or email address
- Sort facilities by name or distance from the selected municipality
- View facilities as markers on an interactive OpenStreetMap map
- Select a facility in the results list to open its marker and details
- Receive welcome suggestions based on the current average weather in Finland
- Receive indoor or outdoor activity suggestions based on temperature and rainfall

## How It Works

1. The user selects a municipality, facility type and date.
2. Open-Meteo Geocoding converts the municipality name into coordinates.
3. Open-Meteo Forecast retrieves the weather forecast for those coordinates.
4. LIPAS retrieves matching sports facilities in the municipality.
5. The application displays the weather, facility list and map markers.
6. Name, contact and sorting controls filter the previously downloaded results without making a new API search.

## External APIs

The application requires an internet connection and uses the following public services:

- **LIPAS API**: sports and recreational facility data, including names, locations, types and contact information
- **Open-Meteo Forecast API**: daily and hourly weather data
- **Open-Meteo Geocoding API**: municipality and place names converted to geographic coordinates
- **OpenStreetMap**: map tiles and map rendering through Leaflet

## Requirements

- Python 3.10 or newer
- Internet access
- A desktop environment supported by PySide6 and Qt WebEngine

Python packages used by the application:

- `PySide6`
- `PySide6-WebEngine`
- `requests`
- `geopy`
- `pytest`

## Installation

From the project root, create and activate a virtual environment:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Linux and macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the Application

From the project root:

```bash
python main.py
```

If `python` is not linked to Python 3 on your system, use:

```bash
python3 main.py
```

## Running Tests

Run the test suite from the project root:

```bash
python -m pytest -q
```

The tests cover activity search coordination, controller behavior and facility filtering.

## Project Structure

```text
software-design-activity-planner/
├── application/       Application use cases and service interfaces
├── controllers/       Connections between the UI and application logic
├── data/              Municipality lists, facility types and suggestion data
├── models/            Domain objects for locations, weather and facilities
├── services/          API clients, filtering and sorting logic
├── views/             PySide6 widgets, styles and map view
├── tests/             Automated pytest tests
├── main.py            Application startup and dependency composition
└── requirements.txt   Python dependencies
```

## Software Design

The project uses a layered structure to separate the desktop interface from API access and application behavior:

- **Main window and widgets** present the UI and emit user actions
- **Controllers** translate UI actions into application requests
- **Application services** coordinate geocoding, weather and facility searches
- **Service classes** communicate with external APIs
- **Models** convert external API responses into domain objects

The implementation also demonstrates:

- **Ports and adapters** through protocol-based interfaces in `application/ports.py`
- **Dependency injection** when building services in `main.py`
- **Observer pattern** through Qt signals and slots
- **Strategy pattern** through interchangeable facility sorting strategies
- **Composition** by combining the geocoding, weather and LIPAS services in `ActivitySearchService`

## Data and API Limitations

- The forecast date range depends on the data returned by Open-Meteo and is limited in the UI to 15 days
- Facility searches are limited to 15 results per request
- The available municipality and facility-type lists are supplied locally in the `data/` directory
- Not every LIPAS facility contains coordinates or contact details
- Map tiles require network access and are subject to OpenStreetMap availability

## Course Documentation

The repository includes additional project and design artifacts:

- Use-case image
- Sequence diagram
- Component diagram
- Prototype design document
- Midterm submission design document
- Figma prototype file
