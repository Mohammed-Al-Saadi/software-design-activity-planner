# Open-Meteo "weather codes" (WMO) and what they mean in words

WEATHER_CODES = {
    0: "Clear sky", 
    1: "Mainly clear", 
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog", 48: "Fog",
    51: "Light drizzle", 53: "Drizzle", 55: "Heavy drizzle",
    56: "Freezing drizzle", 57: "Freezing drizzle",
    61: "Light rain", 63: "Rain", 65: "Heavy rain",
    66: "Freezing rain", 67: "Freezing rain",
    71: "Light snow", 73: "Snow", 75: "Heavy snow", 77: "Snow grains",
    80: "Light rain showers", 81: "Rain showers", 82: "Heavy rain showers",
    85: "Snow showers", 86: "Heavy snow showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail",
}

#takes a weather code and looks it up in the dictionary.
def describe_weather_code(code):
    #return  weather code in words, or "" if the code is unknown.
    return WEATHER_CODES.get(code, "")