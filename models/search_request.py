from dataclasses import dataclass

# decorator for the search request parameters 
@dataclass (frozen=True)
class SearchRequest :
    # data from the input fields 
    city :str
    city_code:int
    activity_code :int
    date :str
    