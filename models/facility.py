class Facility:

    def __init__(
        self,
        name,
        latitude,
        longitude,
        facility_type=None,
        raw_data=None
    ):
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
        self.facility_type = facility_type
        self.raw_data = raw_data or {}

    @classmethod
    def from_lipas(cls, data):
        """Build a Facility object from a LIPAS API dictionary."""
        facility_type = data.get("type") or {}
        latitude, longitude = cls._find_center(data)

        return cls(
            name=data.get("name") or "Unnamed facility",
            latitude=latitude,
            longitude=longitude,
            facility_type=facility_type.get("name") or facility_type.get("type-code"), #use code if name doesnt exist 
            raw_data = data #save the complete response from the api 
        )
        
        #read the values from the raw data , return none if empty 

    @property
    def has_position(self):
        return self.latitude is not None and self.longitude is not None
    
    #extract diffrent fields that can be used for the filter
    @property
    def address(self):
        return self._text((self.raw_data.get("location") or {}).get("address"))

    @property
    def status(self):
        return self._text(self.raw_data.get("status"))

    @property
    def owner(self):
        return self._text(self.raw_data.get("owner"))

    @property
    def website(self):
        return self._text(self.raw_data.get("www"))

    @property
    def phone(self):
        return self._text(self.raw_data.get("phone-number"))

    @property
    def email(self):
        return self._text(self.raw_data.get("email")) 
    
    @property
    def has_contact(self):
        #True if there is a website, a phone number or an email.
        return bool(self.website or self.phone or self.email)
         
    #clean the raw data to a string if value exists , return none if doesnt  
    @staticmethod
    def _text(value):
        if value is None:
            return None
        text = str(value).strip()
        return text or None
    

    @staticmethod
    def _find_center(data):
        """Return (latitude, longitude): the average of all points in the
        facility's geometry, or (None, None) if there are none.
        LIPAS uses GeoJSON, so longitude comes FIRST in each pair."""
        location = data.get("location") or {}
        geometries = location.get("geometries") or {}
        points = [] #container to store the list of coordinates 

        def collect(value):
            # Lipas api returns coordinates as a point [lon, lat].
            # A route or area is a nested list of points, 
            # so we keep looking inside lists until we hit the numbers.
            if not isinstance(value, list):
                return
                # validate the list for coordinates 
            if (
                len(value) >= 2
                and isinstance(value[0], (int, float))
                and isinstance(value[1], (int, float))
            ):
                lon, lat = value[:2]
                if -180 <= lon <= 180 and -90 <= lat <= 90:
                    points.append((lon, lat))
                return
            
            for inner in value:
                collect(inner)

        for feature in geometries.get("features") or []:
            collect((feature.get("geometry") or {}).get("coordinates", []))
            # return none if no valid coordinates are found 
        if not points:
            return None, None

         # calculate the center for the rendering 
        longitude = sum(p[0] for p in points) / len(points)
        latitude = sum(p[1] for p in points) / len(points)
        return latitude, longitude