
from dataclasses import dataclass
from abc import ABC, abstractmethod #abstract base class
from geopy.distance import geodesic

# Sorting options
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
    # Stores the filter options selected by the user
    text: str = ""
    only_contactable: bool = False
    sort_by: str = SORT_BY_NAME_ASC #default sorting


class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, facilities, center=None):
        pass # define the method and do nothing



# Sorting strategies
class NameAscendingStrategy(SortingStrategy):
    def sort(self, facilities, center=None):
         # Default: Sort ascending my name (A-Z)
        return sorted(
            facilities,
            key=lambda facility: facility.name.lower()
        )


class NameDescendingStrategy(SortingStrategy):
    def sort(self, facilities, center=None):
         # Default: Sort descending alhabetically (Z-A)
        return sorted(
            facilities,
            key=lambda facility: facility.name.lower(),
            reverse=True
        )


class DistanceStrategy(SortingStrategy):
    def sort(self, facilities, center=None):
        #Sort facilities by distance from the searched city.
        # If no center is available, use default sorting strategy 
        if center is None:
            return NameAscendingStrategy().sort(facilities)

        return sorted(
            facilities,
            key=lambda facility: self._distance_key(facility, center)
        )

    @staticmethod
    def _distance_key(facility, center):

        # Facilities without coordinates go to the end of the list
        if not facility.has_position:
            return (1, 0.0)

        lat, lon = center

        distance = geodesic(
            (lat, lon),
            (facility.latitude, facility.longitude)
        ).km

        return (0, distance)

# Strategy selection
SORT_STRATEGIES = {
    SORT_BY_NAME_ASC: NameAscendingStrategy(),
    SORT_BY_NAME_DESC: NameDescendingStrategy(),
    SORT_BY_DISTANCE: DistanceStrategy(),
}
 
# Filtering function
def apply_filter(facilities, options, center=None):
    search_string = options.text.strip().lower()

    # Filter facilities by name and contact details
    filtered_facilities = [
        facility for facility in facilities
        if search_string in facility.name.lower()
        and (facility.has_contact or not options.only_contactable)
    ]
    # Select the appropriate sorting strategy
    strategy = SORT_STRATEGIES.get(
        options.sort_by,
        SORT_STRATEGIES[SORT_BY_NAME_ASC]
    )

    # return the selected sorting strategy
    return strategy.sort(filtered_facilities, center)
