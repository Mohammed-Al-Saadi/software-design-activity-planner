from models.facility import Facility
from services.base_service import ApiService


class LipasService(ApiService):
     URL = "https://api.lipas.fi/v2/sports-sites"
      # Return a list of facility objects , Limited to 15 
     def get_facilities(self, city_code, activity_code):

        data = self._get_json(self.URL,{
             "city-codes": city_code,
            "type-codes": activity_code,
            "page": 1,
            "page-size": 15
        })

        #list comprehension to return array of facilities 
        return [
            Facility.from_lipas(item)
            for item in data.get("items",[])
            if isinstance(item,dict)
        ]
       
       