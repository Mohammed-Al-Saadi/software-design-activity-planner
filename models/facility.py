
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
