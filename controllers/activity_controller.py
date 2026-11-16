
from models.search_request import SearchRequest


class ActivityController:
    #constructor for the controller
    def __init__(
        self,
        geocoding_service,
        weather_service,
        lipas_service,
        view
    ):
        self.geocoding_service = geocoding_service
        self.weather_service = weather_service
        self.lipas_service = lipas_service
        self.view = view

         
        self.view.search_requested.connect(self.find_activities)
            
    def find_activities(self):
        try:
            #read and validate the user inputs 
            request = self._read_request()
            #lookup the city 
            location  = self.geocoding_service.get_location(request.city)
            # get the weather from the city latitude and longitude and the date
            weather = self.weather_service.get_weather(
                location.latitude,
                location.longitude,
                request.date
            )
            
            facilities = self.lipas_service.get_facilities(
                request.city_code,
                request.activity_code
            )
            self.view.show_results(location,weather,facilities)
            
        except Exception as error :
            self.view.show_error(str(error))
            
    def _read_request(self):
        #read the user input and validate the input 
        city_code = self.view.get_city_code()
        activity_code = self.view.get_activity()
        
        if city_code is None:
            raise ValueError("Please select your desired City.")
        
        if activity_code is None:
            raise ValueError("Please select your desired activity.")
        
        #return a search request object containing the user inputs
        return SearchRequest(
            city=self.view.get_city(),
            city_code=city_code,
            activity_code=activity_code,
            date=self.view.get_weather_date()
        )