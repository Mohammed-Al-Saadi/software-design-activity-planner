from dataclasses import dataclass
from geopy.distance import geodesic

SORT_BY_NAME_ASC = "name_asc"
SORT_BY_NAME_DESC = "name_desc"
SORT_BY_DISTANCE = "distance"

SORT_OPTIONS = [
    ("Name A-Z", SORT_BY_NAME_ASC),
    ("Name Z-A", SORT_BY_NAME_DESC),
    ("Nearest first", SORT_BY_DISTANCE),
]
    
@dataclass(frozen=True)
class FacilityFilter:
    # store what the user can choose in the filter 
    text: str = ""    # filter by the search box entry 
    only_contactable: bool = False #filter by if there is contact details
    sort_by: str = SORT_BY_NAME_ASC      # Sort by name ascending order (default)


def distance_km(lat1, lon1, lat2, lon2):
    """Distance in km between two points."""
    return geodesic(
        (lat1, lon1),
        (lat2, lon2)
    ).km

#return a new list that matches the filter criteria 
#center is the geo location of the searched city 
def apply_filter(facilities, options, center=None):
    
    search_string = options.text.strip().lower()

    filtered_facilities = [
        facility for facility in facilities
        if search_string in facility.name.lower()
        and (facility.has_contact or not options.only_contactable)
    ]

    # Sort by distance
    if options.sort_by == SORT_BY_DISTANCE and center is not None:
        return sorted(
            filtered_facilities,
            key=lambda facility: _distance_key(facility, center)
        )
    # Sort Descending by name (Z-A) 
    if options.sort_by == SORT_BY_NAME_DESC:
        return sorted(
            filtered_facilities,
            key=_name_key,
            reverse=True
        )

    # Default: Sort ascending my name (A-Z)
    return sorted(
        filtered_facilities,
        key=_name_key
    )

#Choose how facilities should be sorted according to user input.
def _sort_key(sort_by, center): 
    if sort_by == SORT_BY_DISTANCE and center is not None:
        return lambda facility: _distance_key(facility, center)
   
    if sort_by == SORT_BY_NAME_DESC:
        return _name_key_reverse 
    
    return _name_key

# return everything to lower case so the soring A-Z works as internted 
def _name_key(facility):
    return facility.name.lower()

def _name_key_reverse(facility):
    return facility.name.lower()

#Calculate distance from the searched city.
#(0, ...) sorts before (1, ...), so facilities without a position go last
def _distance_key(facility, center):
  
    if not facility.has_position:
        return (1, 0.0)

    lat, lon = center

    distance = distance_km(
        lat,
        lon,
        facility.latitude,
        facility.longitude
    )

    return (0, distance)
