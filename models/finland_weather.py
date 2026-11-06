from collections import Counter

from data.weather_codes import describe_weather_code

class FinlandWeather:
    # Get the average weather in finland from several cities weather data 
        #constructor
        def __init__(self, temperature,precipitation,weather_code):
            self.temperature = temperature
            self.precipitation = precipitation
            self.weather_code = weather_code
            
         #access the method as an attribute   
        @property
        def description(self):
            return describe_weather_code(self.weather_code)
        
        @classmethod
        def from_open_meteo(cls,data):
            
            #check if data is list if so use as it is , 
            #if its a single instance of data turn it into a list 
            places = data if isinstance(data, list) else [data]
            
            #extract the current weather data from the places list 
            currents = [(place.get("current") or {}) for place in places]

            temperatures = cls._numbers(currents,"temperature_2m")
            rains = cls._numbers(currents,"precipitation")
            codes = cls._numbers(currents,"weather_code")
            
            #if the current data doesnt exist or is an empty list 
            if not temperatures:
                raise ValueError("No current weather available")
            
            
            return cls(
                #calculate the averages from the current data values 
                temperature= sum(temperatures)/len(temperatures),
                precipitation=sum(rains) / len(rains) if rains else None,
                #use counter to find the most common code ie. that has been repeated the most 
                weather_code = Counter(codes).most_common(1)[0][0] if codes else None
            )
        
        @staticmethod
        #helper method to extract value from each current data      
        def _numbers(currents, key):
            numbers = []

            for c in currents:
                if c.get(key) is not None:
                    numbers.append(c[key])

            return numbers    