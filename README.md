# Outdoor Activity Planner

## APIs Used

- **LIPAS API** – Retrieves sports and recreational facilities in Finnish municipalities, including facility locations, types, and details.
- **Open-Meteo API** – Provides weather forecasts, including temperature, wind speed, precipitation, and weather conditions.
- **Open-Meteo Geocoding API** – Converts municipality or place names into geographic coordinates.

## Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

Or, on systems where Python 3 uses a separate command:

```bash
python3 main.py
```

## Tests

Install the project dependencies (including pytest):

```bash
python -m pip install -r requirements.txt
```

Run the tests from the project root:

```bash
python -m pytest -q
```
