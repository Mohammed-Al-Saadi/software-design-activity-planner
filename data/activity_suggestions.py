# Which activities to suggest at which temperature.
# Every (name, code) pair is one of the facility types in facility_types.py,
# so a click on a suggestion can select it straight in the dropdown.

# set a threshold for amount of rain and suggest indoor activities 
RAINY_MM = 3

INDOOR = [
    ("Public indoor swimming pool", 3110),
    ("Sports hall", 2210),
]

# (warmer than, suggestions). Read from the top: the first row whose temperature is below the average wins.
#   None refers to  "no upper limit".
BANDS = [
    # Below -5 °C
    (-5, [("Ski track", 4402), ("Ski slope", 4110)]),
    # -5 up to 5 °C
    (5, [("Outdoor route", 4403), ("Sports hall", 2210)]),
    # 5 up to 15 °C
    (15, [("Hiking route", 4405), ("Nature trail", 4404),
          ("Disc golf course", 1180)]),
    # 15 up to 22 °C
    (22, [("Biking route", 4412), ("Football stadium", 1350),
          ("Outdoor climbing venue", 4710)]),
    # 22 °C and above
    (None, [("Public beach", 3220), ("Camping", 202)]),
]


def suggest_activities(temperature, precipitation):
  
    # for eg A cold, snowy day is still good for skiing, so rain only matters
    # when it is not freezing.
    if precipitation is not None and precipitation > RAINY_MM and temperature > 0:
        return INDOOR
    # loop through the other activities in Bands 
    for limit, activities in BANDS:
        if limit is None or temperature < limit:
            return activities

    return INDOOR