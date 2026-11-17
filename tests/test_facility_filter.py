from models.facility import Facility
from services.facility_filter import (
    SORT_BY_DISTANCE,
    FacilityFilter,
    apply_filter,
)


def test_name_filter_ignores_case_and_outer_whitespace():
    facilities = [
        Facility("City Pool", None, None),
        Facility("Forest Trail", None, None),
    ]

    result = apply_filter(facilities, FacilityFilter(text="  POOL "))

    assert [facility.name for facility in result] == ["City Pool"]


def test_contact_filter_excludes_facilities_without_contact():
    facilities = [
        Facility("Pool", None, None, raw_data={"www": "https://example.com"}),
        Facility("Trail", None, None),
    ]

    result = apply_filter(
        facilities,
        FacilityFilter(only_contactable=True),
    )

    assert [facility.name for facility in result] == ["Pool"]
