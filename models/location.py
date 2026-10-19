
class Location:
# Location object definition 
    def __init__(self, name, latitude, longitude):
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
#class method for Location Object creation 
    @classmethod
    def from_geocoding (cls,data):
     # method for creating and returning the location object (Factory)
         return cls(data["name"], data["latitude"], data["longitude"])